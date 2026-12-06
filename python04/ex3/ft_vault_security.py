#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_vault_security.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:46:43 by tschwab           #+#    #+#             #
#    Updated: 2026/12/06 15:34:29 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #


def secure_archive(file: str, action: int = 0,
                   content: str = "") -> tuple(bool, str):
    try:
        with open(file) as f:
            if not action:
                try:
                    data = f.read()
                    return True, data
                except OSError as e:
                    return False, str(e)
            else:
                try:
                    f.write(content)
                except OSError as e:
                    return False, str(e)
    except OSError as e:
        return False, str(e)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    
    print("using 'secure archive' to read from a nonexistent file:")
    result_read = secure_archive("/non/existing/file")
    print(result_read)
    print("\n")

    print("using 'secure archive' to read from an inacessible file:")
    result_read = secure_archive("/etc/shadow")
    print(result_read)
    print("\n")

    print("using 'secure archive' to read from a regular file:")
    result_read = secure_archive("ancient_fragment.txt")
    print(result_read)
    print("\n")

    ok, content = result_read
    print("using 'secure archive' to write previous content to a new file:")
    result_write = secure_archive("new_archive.txt", 1, content)
    print(result_write)