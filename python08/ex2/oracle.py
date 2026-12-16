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


def load_env() -> bool:
    try:
        from dotenv import load_dotenv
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
    return load_dotenv()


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
                    print(f"[WARNING] key is not set: {key} using default "
                          f"value: {DEFAULTS[key]!r}", file=sys.stderr)
                else:
                    print("[WARNING] No default value for "
                          f"{key}", file=sys.stderr)
        elif mode == "production":
            for key in missing:
                print(f"[ERROR] key is not set: {key}", file=sys.stderr)
            sys.exit(1)


def warn_log_level(env: dict[str, str | None], mode: str) -> None:
    if mode == "production" and env["LOG_LEVEL"] == "DEBUG":
        print(f"[WARNING] {env['LOG_LEVEL']} logging in production may "
              "expose sensitive data.")


if __name__ == "__main__":
    loaded = load_env()

    env: dict[str, str | None] = {key: os.getenv(key) for key in KEYS}
    missing: list[str] = [k for k, v in env.items() if v is None]

    mode = resolve_mode(env, missing)
    handle_missing(env, missing, mode)
    warn_log_level(env, mode)
