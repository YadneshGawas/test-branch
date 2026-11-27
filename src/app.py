"""Minimal app that imports both declared direct dependencies."""

import requests
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    print(f"requests version: {requests.__version__}")
    print("python-dotenv imported successfully")
    print("CodeGuard dependency scan test is ready.")


if __name__ == "__main__":
    main()
