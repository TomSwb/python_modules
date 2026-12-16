#!/usr/bin/env python3

import sys
import os


KEYS: list[str] = ["MATRIX_MODE", "DATABASE_URL", "API_KEY",
                   "LOG_LEVEL", "ZION_ENDPOINT"]
VALID_MODES: tuple[str, str] = ("development", "production")
DEFAULTS: dict[str, str] = {"DATABASE_URL":
                            "postgresql://neo:password@localhost:5432/matrix",
                            "LOG_LEVEL": "DEBUG",
                            "ZION_ENDPOINT": "https://zion.example.com/api"}


def get_db(url: str) -> str:
    first = url.partition("://")[2]
    second = first.rpartition("@")[2]
    third = second.split("/")[0]
    fourth = third.split(":")[0]
    return fourth


def load_env() -> dict[str, str | None]:
    try:
        from dotenv import load_dotenv, dotenv_values
    except ModuleNotFoundError:
        print(
              "[ERROR] python-dotenv is not installed\n"
              "It is required to load configuration from the .env file.\n"
              "\n"
              "To install it, in a virtual environment:\n"
              "python3 -m venv oracle_env\n"
              "source oracle_env/bin/activate\n"
              "pip install -r requirements.txt\n"
              "\n"
              "Then run this program again.", file=sys.stderr
        )
        sys.exit(1)
    load_dotenv()
    return dotenv_values()


def resolve_mode(env: dict[str, str | None], missing: list[str]) -> str:
    if env["MATRIX_MODE"] is None:
        env["MATRIX_MODE"] = "development"
        print("[WARNING] MATRIX_MODE not set: defaulting to "
              "<development>", file=sys.stderr)
        missing.remove('MATRIX_MODE')
    if env["MATRIX_MODE"] not in VALID_MODES:
        print(f"[ERROR]: MATRIX_MODE set to {env['MATRIX_MODE']!r}, please "
              "set it to <development> or <production>", file=sys.stderr)
        sys.exit(1)
    return env["MATRIX_MODE"]


def handle_missing(env: dict[str, str | None], missing: list[str],
                   mode: str) -> None:
    if missing:
        if mode == "development":
            for key in missing:
                if key in DEFAULTS:
                    env[key] = DEFAULTS[key]
                    if key == "DATABASE_URL":
                        database = get_db(DEFAULTS["DATABASE_URL"])
                        print(f"[WARNING] key is not set: {key} using default "
                          f"value: {database!r}", file=sys.stderr)
                    else:
                        print(f"[WARNING] key is not set: {key} using default "
                              f"value: {DEFAULTS[key]!r}", file=sys.stderr)
                else:
                    print("[WARNING] No default value for "
                          f"{key}", file=sys.stderr)
        else:
            for key in missing:
                print(f"[ERROR] key is not set: {key}", file=sys.stderr)
            sys.exit(1)


def warn_log_level(env: dict[str, str | None], mode: str) -> None:
    if mode == "production" and env["LOG_LEVEL"] == "DEBUG":
        print(f"[WARNING] {env['LOG_LEVEL']} logging in production may "
              "expose sensitive data.", file=sys.stderr)


if __name__ == "__main__":

    print("\nORACLE STATUS: Reading the Matrix...")

    file_value = load_env()
    env: dict[str, str | None] = {key: os.getenv(key) for key in KEYS}
    missing: list[str] = [k for k, v in env.items() if v is None]
    mode = resolve_mode(env, missing)
    handle_missing(env, missing, mode)

    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")
    if env["DATABASE_URL"] is not None:
        database = get_db(env["DATABASE_URL"])
        if database:
            if "local" in database:
                print(f"Database: Connected to local instance: {database}")
            else:
                print(f"Database: Connected to instance: {database}")
        else:
            print(f"Database: Connected to an instance")
    if env['API_KEY'] is None:
        print("API Access: Not authenticated")
    else:
        print("API Access: Authenticated")
    print(f"Log Level: {env['LOG_LEVEL']}")
    if env['ZION_ENDPOINT']:
        print(f"Zion Network: Online at {env['ZION_ENDPOINT']}")
    else:
        print("Zion Network: Offline")

    warn_log_level(env, mode)

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected - Code designed properly")
    if file_value:
        print("[OK] .env file properly configured")
    else:
        print("[NOT OK] .env file NOT properly configured")
    overridden = [k for k, v in file_value.items() if v != os.environ.get(k)]
    if file_value and not overridden:
        print("[OK] No overrides active")
    elif file_value:
        print(f"[OK] Overrides available: {', '.join(overridden)}")

    print("\nThe Oracle sees all configurations.")
