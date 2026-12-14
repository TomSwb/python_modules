#!/usr/bin/env python3

import sys
import os
import site


def in_env() -> None:
    print("\nMATRIX STATUS: Welcome to the construct")

    print(f"\nCurrent Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")

    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting")
    print("the global system.")

    print("\nPackage installation path:")
    print(site.getsitepackages()[0])


def not_in_env() -> None:
    print("\nMATRIX STATUS: You're still plugged in")

    print(f"\nCurrent Python: {sys.executable}")
    print("Virtual Environment: None detected")

    print("\nWARNING: You're in the global environment!")
    print("The machines can see everything you install.")

    print("\nTo enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate # On Unix")
    print("matrix_env\\Scripts\\activate # On Windows")

    print("\nThen run this program again.")


def detect_env() -> bool:
    if sys.prefix == sys.base_prefix:
        return False
    return True


if __name__ == "__main__":

    if not detect_env():
        not_in_env()
    else:
        in_env()
