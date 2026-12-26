#!/bin/sh
set -e
python3 - <<'PY'
import subprocess, socket, sys, os
sock = "/tmp/general-pipe-pkg-test.sock"
p = subprocess.Popen([sys.executable, "general_pipe_server.py", sock],
                     stdout=subprocess.PIPE, text=True)
assert "ready" in p.stdout.readline()
c = socket.socket(socket.AF_UNIX); c.connect(sock)
c.sendall(b"kari-incremental-pca")
reply = c.recv(4096).decode(); c.close()
assert "generation=889" in reply and "fp=ed5e906c" in reply, reply
c = socket.socket(socket.AF_UNIX); c.connect(sock)
c.sendall(b"shutdown"); c.recv(100); c.close()
p.wait(timeout=5)
print("TEST-OK")
PY
