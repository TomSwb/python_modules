#!/usr/bin/env python3


def secure_archive(file: str, action: str = "read",
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "read":
            with open(file) as f:
                data = f.read()
                return True, data
        elif action == "write":
            with open(file, "w") as f:
                f.write(content)
                return True, "Content successfully written to file"
        else:
            return False, "Unknown action"
    except (OSError, UnicodeDecodeError) as e:
        return False, str(e)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    result_read = secure_archive("/not/existing/file")
    print(f"{result_read}\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    result_read = secure_archive("/etc/shadow")
    print(f"{result_read}\n")

    print("Using 'secure_archive' to read from a regular file:")
    result_read = secure_archive("ancient_fragment.txt")
    print(f"{result_read}\n")

    ok, content = result_read
    if ok:
        print("Using 'secure_archive' to write previous content"
              " to a new file:")
        result_write = secure_archive("new_archive.txt", "write", content)
        print(result_write)
    else:
        result_write = False, "Nothing to write"
        print(result_write)
