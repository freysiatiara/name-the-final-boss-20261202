import os

NAME = "Null Meridian"


def entry_path():
    return os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"


def main():
    text = NAME
    if not 1 <= len(text) <= 60:
        raise ValueError("entry must be 1 to 60 characters")
    path = entry_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("entry output does not match")


if __name__ == "__main__":
    main()
