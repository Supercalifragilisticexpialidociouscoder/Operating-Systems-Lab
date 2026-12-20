# Week 3(2) - File I/O System Calls

**Aim:** Write a program that copies a file using the I/O system calls open(), read(), write() and close(), and handles errors returned by each call.

## Files

- [`mycp.py`](mycp.py)

## Output

**Copying files and error handling**

![Copying files and error handling](output/output_1.png)

## Observation

- os.open() returns a file descriptor (3 for the source, 4 for the destination, as seen in strace). O_CREAT|O_TRUNC creates or empties the destination file.
- os.read() returns the bytes read and an empty result at end of file; the 1 MB file needed 245 reads with a 4096-byte buffer. os.write() is looped to handle partial writes.
- Every call is wrapped in try/except OSError and prints the errno and message: missing file (errno 2), no permission (errno 13), invalid destination folder, directory as source, and wrong arguments.
- os.close() releases both descriptors. cmp confirms the copy is identical to the original.
