"""
OS Lab - Week 3(1) Program 1 : fork(), getpid(), getppid(), wait()
The parent creates a child process. Both print their PID and their
parent's PID. The parent waits for the child and prints its exit status.
"""
import os
import sys
import time

print(f"Before fork: PID = {os.getpid()}, PPID = {os.getppid()} (shell)", flush=True)

try:
    pid = os.fork()                         # create a new process
except OSError as e:                        # fork failed
    print("fork failed:", e)
    sys.exit(1)

if pid == 0:                                # ---- child process ----
    print(f"[Child ] PID = {os.getpid()}, PPID = {os.getppid()}  (fork returned 0)",
          flush=True)
    for i in range(1, 4):
        print(f"[Child ] working... step {i}", flush=True)
        time.sleep(1)
    print("[Child ] finished, exiting with status 7", flush=True)
    os._exit(7)
else:                                       # ---- parent process ----
    print(f"[Parent] PID = {os.getpid()}, PPID = {os.getppid()}  "
          f"(fork returned child PID {pid})", flush=True)
    print(f"[Parent] waiting for child {pid} to finish...", flush=True)

    done, status = os.wait()                # block until child exits

    if os.WIFEXITED(status):
        print(f"[Parent] child {done} terminated, exit status = {os.WEXITSTATUS(status)}")
    print("[Parent] done.")
