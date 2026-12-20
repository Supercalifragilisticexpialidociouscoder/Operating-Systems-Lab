# Week 3(1) - Process System Calls

**Aim:** Write programs that use the process system calls fork(), exec(), wait(), getpid() and getppid(), and explain the parent-child relationship from the output.

## Files

- [`fork_wait.py`](fork_wait.py)
- [`fork_exec.py`](fork_exec.py)
- [`orphan.py`](orphan.py)

## Output

**Running fork_wait.py**

![Running fork_wait.py](output/output_1.png)

**Running fork_exec.py and orphan.py**

![Running fork_exec.py and orphan.py](output/output_2.png)

## Observation

- os.fork() is called once but returns twice: it returns the child's PID (581) in the parent and 0 in the child.
- The child's PPID equals the parent's PID (580), and the parent's PPID is the shell (577). This shows the parent-child hierarchy: shell -> parent -> child.
- os.wait() blocks the parent until the child terminates; os.WEXITSTATUS() gives the child's exit code (7).
- os.execvp() replaces the child's program with a new program (ls, date). The PID stays the same. If exec fails (no_such_program) it raises OSError, so the child prints the error and exits with status 127.
- In orphan.py the parent exits without wait(); the running child is adopted by init (PID 1), so its getppid() changes from 589 to 1.
