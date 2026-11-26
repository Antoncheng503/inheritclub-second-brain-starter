#!/usr/bin/env python3
"""把 dist/ 打包成單一 _worker.js，部署到 Cloudflare Pages 專案（進階模式）。

用法：python3 deploy_pages.py [--dry-run]
需要能連 api.cloudflare.com，並以 Authorization: Bearer <API Token> 驗證
（Token 權限：Account › Cloudflare Pages › Edit）。
在 Claude 雲端環境裡，Token 由網路代理自動帶入，不需要設定環境變數。
"""
import base64, json, mimetypes, os, subprocess, sys, tempfile

ACCOUNT = "2d2fac396573541db86b72c9975c1a47"
PROJECT = "inheritclub-muse"
BRANCH = "main"
DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")

TYPES = {".html": "text/html; charset=utf-8", ".jpg": "image/jpeg", ".png": "image/png",
         ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8"}

def build_worker():
    files = {}
    for root, _, names in os.walk(DIST):
        for n in sorted(names):
            full = os.path.join(root, n)
            rel = "/" + os.path.relpath(full, DIST).replace(os.sep, "/")
            ext = os.path.splitext(n)[1].lower()
            ctype = TYPES.get(ext) or mimetypes.guess_type(n)[0] or "application/octet-stream"
            files[rel] = [ctype, base64.b64encode(open(full, "rb").read()).decode()]
    return """const FILES = %s;
const SECURITY = {
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "X-Robots-Tag": "noindex"
};
function decode(b64) {
  const bin = atob(b64); const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method Not Allowed", {status: 405});
    let path = decodeURIComponent(url.pathname);
    if (path.endsWith("/")) path += "index.html";
    if (path === "/index") path = "/index.html";
    const hit = FILES[path];
    if (!hit) return new Response("Not Found", {status: 404, headers: {"Content-Type": "text/plain; charset=utf-8", ...SECURITY}});
    const isHtml = hit[0].startsWith("text/html");
    const headers = {"Content-Type": hit[0], "Cache-Control": isHtml ? "public, max-age=300" : "public, max-age=86400", ...SECURITY};
    return new Response(request.method === "HEAD" ? null : decode(hit[1]), {headers});
  }
};
""" % json.dumps(files, separators=(",", ":"))

def main():
    worker = build_worker()
    tmp = tempfile.mkdtemp()
    wpath = os.path.join(tmp, "_worker.js")
    open(wpath, "w").write(worker)
    mpath = os.path.join(tmp, "manifest.json")
    open(mpath, "w").write("{}")
    print("worker size: %.0f KB" % (len(worker) / 1024))
    if "--dry-run" in sys.argv:
        print(wpath); return
    url = "https://api.cloudflare.com/client/v4/accounts/%s/pages/projects/%s/deployments" % (ACCOUNT, PROJECT)
    cmd = ["curl", "-sS", "-X", "POST", url,
           "-F", "manifest=<" + mpath, "-F", "branch=" + BRANCH,
           "-F", "_worker.js=@%s;type=application/javascript+module;filename=_worker.js" % wpath]
    token = os.environ.get("CLOUDFLARE_API_TOKEN")
    if token:
        cmd += ["-H", "Authorization: Bearer " + token]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    d = json.loads(out)
    r = d.get("result") or {}
    print("success:", d.get("success"), d.get("errors"))
    print("deployment:", r.get("id"), r.get("url"))

if __name__ == "__main__":
    main()
