import subprocess, threading, time
from http.server import HTTPServer, BaseHTTPRequestHandler

forks = 0
execs = 0

def bpf_reader():
    global forks, execs
    cmd = ["bpftrace", "-e", "tracepoint:sched:sched_process_fork { @f = count(); } tracepoint:syscalls:sys_enter_execve { @e = count(); } interval:s:1 { print(@f); print(@e); clear(@f); clear(@e); }"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    for line in p.stdout:
        line = line.strip()
        if line.startswith("@f:"):
            forks += int(line.split(":")[1].strip())
        elif line.startswith("@e:"):
            execs += int(line.split(":")[1].strip())

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4")
            self.end_headers()
            body = f"# HELP ebpf_process_forks_total Total process forks via eBPF\n# TYPE ebpf_process_forks_total counter\nebpf_process_forks_total {forks}\n# HELP ebpf_process_execs_total Total execve calls via eBPF\n# TYPE ebpf_process_execs_total counter\nebpf_process_execs_total {execs}\n"
            self.wfile.write(body.encode())
        else:
            self.send_response(404)
            self.end_headers()
    def log_message(self, *args): pass

threading.Thread(target=bpf_reader, daemon=True).start()
HTTPServer(("0.0.0.0", 9435), Handler).serve_forever()
