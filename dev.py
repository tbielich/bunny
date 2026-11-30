"""Run with python3 dev.py from the repository root."""
import os
import subprocess
import threading
import time
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

os.chdir(Path(__file__).resolve().parent)
def git(*args):
    return subprocess.check_output(["git", *args], text=True, timeout=30).strip()

def sync():
    while True:
        try:
            if git("branch", "--show-current") == "main" and not git("status", "--porcelain"):
                git("fetch", "origin", "main")
                if git("rev-parse", "HEAD") != git("rev-parse", "origin/main"):
                    git("merge", "--ff-only", "origin/main")
                    print("Git sync complete", flush=True)
        except (subprocess.SubprocessError, OSError) as exc:
            print("Sync skipped:", exc, flush=True)
        time.sleep(5)

SCRIPT = b"""<script>
(async function(){
 let version;
 async function check(){
  try {
   const r=await fetch('/__version',{cache:'no-store'});
   if(!r.ok)return;
   const next=await r.text();
   if(version && version!==next) location.reload();
   version=next;
  }catch(e){}
 }
 await check(); setInterval(check,1000);
})();
</script>"""

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/__version":
            try:
                data = git("rev-parse", "HEAD").encode()
            except subprocess.SubprocessError:
                self.send_error(503)
                return
            self.respond(data, "text/plain")
            return
        path = Path(self.translate_path(self.path))
        if path.is_dir():
            path = path / "index.html"
        if path.is_file() and path.suffix == ".html":
            data = path.read_bytes()
            self.respond(data.replace(b"</body>", SCRIPT+b"</body>") if b"</body>" in data else data+SCRIPT, "text/html; charset=utf-8")
            return
        super().do_GET()

    def respond(self, data, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    threading.Thread(target=sync, daemon=True).start()
    print("Open http://localhost:8000/scenes/garden/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
