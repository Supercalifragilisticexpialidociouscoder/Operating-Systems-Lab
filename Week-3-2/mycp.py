"""
OS Lab - Week 3(2) : Copy a file using the low-level I/O system calls
                      os.open(), os.read(), os.write() and os.close()
Usage   : python3 mycp.py <source> <destination>
Every system call is checked and errors are reported with errno and message.
"""
import os
import stat
import sys

BUF_SIZE = 4096


def error(call, name, e):
    print(f"{call}(\"{name}\") failed: {e.strerror} (errno {e.errno})")
    sys.exit(1)


def main():
    if len(sys.argv) != 3:
        print(f"Usage: python3 {sys.argv[0]} <source> <destination>")
        sys.exit(1)
    src_name, dst_name = sys.argv[1], sys.argv[2]

    # 1. open source file for reading
    try:
        src = os.open(src_name, os.O_RDONLY)
    except OSError as e:
        error("open", src_name, e)

    # keep the same permission bits as the source file
    st = os.fstat(src)
    if stat.S_ISDIR(st.st_mode):
        print(f"{src_name} is a directory, not a file")
        os.close(src)
        sys.exit(1)

    # 2. open / create destination file for writing (truncate if it exists)
    try:
        dst = os.open(dst_name, os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                      st.st_mode & 0o777)
    except OSError as e:
        os.close(src)
        error("open", dst_name, e)

    # 3. read from source and write to destination in blocks
    total = calls = 0
    try:
        while True:
            data = os.read(src, BUF_SIZE)          # returns b"" at end of file
            if not data:
                break
            done = 0
            while done < len(data):                # handle partial writes
                done += os.write(dst, data[done:])
            total += len(data)
            calls += 1
    except OSError as e:
        os.close(src)
        os.close(dst)
        error("read/write", src_name, e)

    # 4. close both files
    try:
        os.close(src)
        os.close(dst)
    except OSError as e:
        error("close", dst_name, e)

    print(f"Copied {total} bytes from '{src_name}' to '{dst_name}' "
          f"using {calls} read() calls.")


if __name__ == "__main__":
    main()
