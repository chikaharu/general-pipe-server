#!/usr/bin/env python3
"""general-pipe-server: resident daemon holding index + counter store.
Receives address messages, returns load place + fingerprint.
No streaming: entity stays at its address."""
import socket, os, sys, hashlib, struct

SOCK = sys.argv[1] if len(sys.argv) > 1 else "/tmp/general-pipe.sock"
CARD = "/home/hatch/workspace/experiments/card-unify-remodel/card.blnk"
counter = {b"kari-incremental-pca": (889, 3, 0xed5e906c)}

if os.path.exists(SOCK):
    os.unlink(SOCK)
srv = socket.socket(socket.AF_UNIX)
srv.bind(SOCK)
srv.listen(8)
print("ready", SOCK, flush=True)
while True:
    conn, _ = srv.accept()
    msg = conn.recv(4096).strip()
    if msg == b"shutdown":
        conn.sendall(b"bye")
        conn.close()
        break
    gen, ref, fp = counter.get(msg, (0, 0, 0))
    reply = f"load={CARD} generation={gen} refcount={ref} fp={fp:08x}".encode()
    conn.sendall(reply)
    conn.close()
srv.close()
os.unlink(SOCK)
