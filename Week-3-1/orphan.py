"""
OS Lab - Week 3(1) Program 3 : parent-child relationship / orphan process
The parent exits before the child. The child's getppid() changes because
the orphan is adopted by init / systemd.
"""
import os
import time

pid = os.fork()

if pid == 0:
    print(f"[Child ] PID {os.getpid()}, parent is {os.getppid()}", flush=True)
    time.sleep(2)                                  # parent exits meanwhile
    print(f"[Child ] parent has exited, new parent is {os.getppid()} (orphan adopted)",
          flush=True)
    os._exit(0)

print(f"[Parent] PID {os.getpid()} created child {pid} and exits without wait()",
      flush=True)
