"""Hello from the MLH Codespaces challenge."""

from pathlib import Path


def list_repo_files():
    for path in sorted(Path(__file__).parent.iterdir()):
        if not path.name.startswith(".") and path.is_file():
            print(f"{path.name}: {path.stat().st_size} bytes")


def main():
    print("Hello, Open Source Week! Edited in a GitHub Codespace.")
    list_repo_files()


if __name__ == "__main__":
    main()
