import sys
from pathlib import Path

# Conservative cap for a CLI that prints a whole file to stdout.
MAX_FILE_BYTES = 1_048_576  # 1 MiB


class FileTooLargeError(ValueError):
    """The file exceeds MAX_FILE_BYTES."""


def read_text_file(path: Path, max_bytes: int = MAX_FILE_BYTES) -> str:
    """Read a UTF-8 text file if it exists and is within the size cap.

    The cap is inclusive: a file of exactly max_bytes is allowed; one byte
    over is rejected.
    """
    size = path.stat().st_size
    if size > max_bytes:
        raise FileTooLargeError(
            f"File too large: {size} bytes (limit {max_bytes} bytes)"
        )
    return path.read_text(encoding="utf-8")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python file_reader.py <path-to-text-file>")
        sys.exit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print("File not found:", path)
        sys.exit(1)

    try:
        text = read_text_file(path)
    except FileTooLargeError as e:
        print(e)
        sys.exit(1)
    except UnicodeDecodeError:
        print("File is not valid UTF-8 text.")
        sys.exit(1)

    print(text)


if __name__ == "__main__":
    main()
