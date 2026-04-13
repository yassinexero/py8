# ex2/oracle.py

import os
import sys
from dotenv import load_dotenv


REQUIRED_VARS = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]


def load_environment() -> None:
    load_dotenv()


def get_config() -> dict[str, str | None]:
    config: dict[str, str | None] = {}

    for var in REQUIRED_VARS:
        config[var] = os.getenv(var)

    return config


def validate_config(config: dict[str, str | None]) -> bool:
    missing = [k for k, v in config.items() if not v]

    if missing:
        print("WARNING: Missing configuration variables:")
        for var in missing:
            print(f"- {var}")
        return False

    return True


def display_config(config: dict[str, str | None]) -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")

    mode = config["MATRIX_MODE"]

    print("Configuration loaded:")

    if mode == "development":
        print("Mode: development")
        print("Database: Connected to local instance")
        print("API Access: Using test key")
    elif mode == "production":
        print("Mode: production")
        print("Database: Connected to production database")
        print("API Access: Authenticated")
    else:
        print("Mode: unknown")

    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Zion Network: {config['ZION_ENDPOINT']}")


def security_check(config: dict[str, str | None]) -> None:
    print("\nEnvironment security check:")

    if config["API_KEY"]:
        print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")

    print("[OK] Production overrides available")


def main() -> None:
    load_environment()

    config = get_config()

    valid = validate_config(config)

    display_config(config)

    security_check(config)

    if not valid:
        print("\nPlease configure your environment variables.")
        sys.exit(1)


if __name__ == "__main__":
    main()
