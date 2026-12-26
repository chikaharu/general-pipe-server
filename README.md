# general-pipe-server

Resident daemon for address-based process communication.
No streaming: clients send an address message, the daemon returns
the load place, generation, reference count, and fingerprint.
The entity stays at its address; the store carries counters only.

Measured: daemon reply median 0.036 ms (process-start search 216 ms).
Card example: 65 bytes LNK binary.

License: MIT OR Apache-2.0
