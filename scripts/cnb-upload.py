#!/usr/bin/env python3
"""Upload files to a CNB release using the public OpenAPI.

Environment:
  CNB_TOKEN  CNB access token with repo-release:rw

The release is looked up by tag; with --create it is created if missing.
Large files are streamed to the pre-signed upload URL and then confirmed.
"""
import argparse
import hashlib
import http.client
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.cnb.cool"
CHUNK = 8 * 1024 * 1024


class CnbError(RuntimeError):
    pass


def api_call(method, path, token, body=None, allow_404=False, timeout=120):
    url = path if path.startswith("http") else API + path
    headers = {
        "Authorization": "Bearer " + token,
        "Accept": "application/vnd.cnb.api+json",
        "User-Agent": "c7-cnb-upload/1.0",
    }
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            if not raw:
                return None
            return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        if allow_404 and exc.code == 404:
            return None
        raise CnbError("%s %s -> HTTP %s: %s" % (method, url, exc.code, detail[:1200]))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(CHUNK)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def put_file(url, path, size, timeout=1800):
    parts = urllib.parse.urlsplit(url)
    if parts.scheme not in ("http", "https"):
        raise CnbError("unsupported upload URL: " + url)
    cls = http.client.HTTPSConnection if parts.scheme == "https" else http.client.HTTPConnection
    conn = cls(parts.hostname, parts.port or (443 if parts.scheme == "https" else 80), timeout=timeout)
    target = parts.path or "/"
    if parts.query:
        target += "?" + parts.query
    conn.putrequest("PUT", target, skip_accept_encoding=True)
    conn.putheader("Content-Length", str(size))
    conn.putheader("Content-Type", "application/octet-stream")
    conn.putheader("User-Agent", "c7-cnb-upload/1.0")
    conn.endheaders()
    sent = 0
    started = time.time()
    try:
        with open(path, "rb") as f:
            while True:
                block = f.read(CHUNK)
                if not block:
                    break
                conn.send(block)
                sent += len(block)
        resp = conn.getresponse()
        body = resp.read()
    finally:
        conn.close()
    elapsed = max(time.time() - started, 0.001)
    if resp.status not in (200, 201, 204):
        raise CnbError("PUT %s -> HTTP %s: %s" % (parts.netloc, resp.status, body[:800].decode("utf-8", "replace")))
    if sent != size:
        raise CnbError("uploaded %d of %d bytes" % (sent, size))
    return elapsed


def asset_list(release):
    if isinstance(release, dict):
        assets = release.get("assets")
        if isinstance(assets, list):
            return assets
        data = release.get("data")
        if isinstance(data, dict) and isinstance(data.get("assets"), list):
            return data["assets"]
    return []


def ensure_release(repo, tag, token, args):
    path = "/%s/-/releases/tags/%s" % (repo, urllib.parse.quote(tag, safe=""))
    release = api_call("GET", path, token, allow_404=True)
    if release is not None:
        print("release exists: %s id=%s" % (tag, release.get("id")), flush=True)
        return release
    if not args.create:
        raise CnbError("release tag %r not found (pass --create to create it)" % tag)
    body = {
        "tag_name": tag,
        "target_commitish": args.commitish,
        "name": args.name or tag,
        "body": args.body or "",
        "draft": False,
        "prerelease": bool(args.prerelease),
    }
    release = api_call("POST", "/%s/-/releases" % repo, token, body)
    if not isinstance(release, dict) or "id" not in release:
        raise CnbError("unexpected release creation response: %r" % (release,))
    print("created release: %s id=%s" % (tag, release["id"]), flush=True)
    return release


def upload_one(repo, tag, release_id, token, path, asset_name, args):
    if not os.path.isfile(path):
        raise CnbError("not a file: " + path)
    size = os.path.getsize(path)
    digest = sha256_file(path)
    print("uploading %s (%d bytes, sha256 %s)" % (asset_name, size, digest), flush=True)
    last_error = None
    for attempt in range(1, 4):
        try:
            meta = api_call(
                "POST",
                "/%s/-/releases/%s/asset-upload-url" % (repo, release_id),
                token,
                {
                    "asset_name": asset_name,
                    "overwrite": True,
                    "size": size,
                    "ttl": args.ttl,
                },
            )
            if not isinstance(meta, dict) or not meta.get("upload_url") or not meta.get("verify_url"):
                raise CnbError("unexpected upload URL response: %r" % (meta,))
            elapsed = put_file(meta["upload_url"], path, size)
            api_call("POST", meta["verify_url"], token, timeout=300)
            print("uploaded %s in %.1fs (%.1f MB/s), confirming..." % (
                asset_name, elapsed, size / elapsed / 1e6), flush=True)
            for _ in range(15):
                rel = api_call("GET", "/%s/-/releases/tags/%s" % (repo, urllib.parse.quote(tag, safe="")), token)
                found = None
                for asset in asset_list(rel):
                    if asset.get("name") == asset_name:
                        found = asset
                        break
                if found is not None and found.get("hash_value") == digest and int(found.get("size", -1)) == size:
                    url = found.get("browser_download_url") or found.get("url")
                    print("OK %s url=%s" % (asset_name, url), flush=True)
                    return url
                time.sleep(2)
            raise CnbError("asset %s did not appear with expected hash after upload" % asset_name)
        except Exception as exc:
            last_error = exc
            print("attempt %d failed: %s" % (attempt, exc), file=sys.stderr, flush=True)
            if attempt < 3:
                time.sleep(5)
    raise CnbError("upload failed for %s: %s" % (path, last_error))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", required=True, help="CNB repo, e.g. org/repo")
    parser.add_argument("--tag", required=True, help="release tag")
    parser.add_argument("--commitish", default="lineage", help="target branch/commit for new release")
    parser.add_argument("--name", default=None, help="release title")
    parser.add_argument("--body", default="", help="release description")
    parser.add_argument("--create", action="store_true", help="create the release if missing")
    parser.add_argument("--prerelease", action="store_true")
    parser.add_argument("--ttl", type=int, default=0, help="asset retention in days, 0 = permanent")
    parser.add_argument("--asset-name", default=None, help="override asset name (single file only)")
    parser.add_argument("files", nargs="+")
    args = parser.parse_args()
    token = os.environ.get("CNB_TOKEN", "").strip()
    if not token:
        parser.error("CNB_TOKEN is not set")
    if args.asset_name and len(args.files) != 1:
        parser.error("--asset-name requires exactly one file")
    release = ensure_release(args.repo, args.tag, token, args)
    release_id = str(release["id"])
    for path in args.files:
        name = args.asset_name or os.path.basename(path)
        upload_one(args.repo, args.tag, release_id, token, path, name, args)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except CnbError as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        sys.exit(1)
