#!/usr/bin/env python3

import alchemy

if __name__ == "__main__":
    print("=== Alembic 4 ===")
    print("Accessing the alchemy module using 'import alchemy'")
    print(f"Testing create_air: {alchemy.create_air()}\n")
    print("Now show that not all functions can be reached")
    try:
        print("This will raise an exception!")
        print("Testing the hidden create_earth: ")
        print(alchemy.create_earth())  # type: ignore [attr-defined]
    except AttributeError as e:
        print(f"{e.__class__.__name__}: {e}\n")

# ====================================================
# This "ignore" is only used to remove the mypy error.
# In normal cases this SHOULD trigger:
# "ft_alembic_4.py:8: error: Module has no attribute
# "create_earth"; maybe "create_air"?  [attr-defined]"
# ====================================================
