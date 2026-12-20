"""
OS Lab - Week 3(1) Program 2 : fork() + exec() + wait()
The child replaces itself with a new program using os.execvp().
The parent waits for every child and reports how it ended.
"""
import os
import sys


def run(argv):
    pid = os.fork()
    if pid == 0:                                       # child
        print(f"[Child  {os.getpid()}] PPID {os.getppid()} -> exec(\"{argv[0]}\")",
              flush=True)
        try:
            os.execvp(argv[0], argv)                   # never returns on success
        except OSError as e:
            print("execvp failed:", e.strerror, flush=True)
            os._exit(127)
    _, status = os.waitpid(pid, 0)                     # parent
    if os.WIFEXITED(status):
        print(f"[Parent {os.getpid()}] child {pid} exited with status "
              f"{os.WEXITSTATUS(status)}\n", flush=True)


print(f"[Parent {os.getpid()}] started by shell {os.getppid()}\n", flush=True)
run(["ls", "-l"])
run(["date"])
run(["no_such_program"])                              # shows exec failure
print(f"[Parent {os.getpid()}] all children finished.")
