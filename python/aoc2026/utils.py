import inspect
from pathlib import Path

INPUT_DIR = Path(__file__).parent / "data"

def get_input(day, sample = False):
    """Reads the input file for a given day"""
    suffix = "_sample" if sample else ""
    file_path = INPUT_DIR / f"day{day:02d}{suffix}.txt"

    if not file_path.exists():
        raise FileNotFoundError(f"Missing file: {file_path}")

    data = file_path.read_text(encoding="utf-8")
    return data.rstrip("\r\n")


def get_lines(day, sample = False):
    """Returns the input split into a list of lines."""
    data = get_input(day=day, sample=sample)
    return data.splitlines()

