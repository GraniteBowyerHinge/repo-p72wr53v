"""File utility functions."""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional


def read_text_file(filepath: str) -> str:
    """Read and return the contents of a text file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {filepath}")
    return path.read_text(encoding="utf-8")


def write_text_file(filepath: str, content: str) -> None:
    """Write content to a text file, creating directories if needed."""
    if not isinstance(content, str):
        raise TypeError("Content must be a string")
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def read_json_file(filepath: str) -> Any:
    """Read and parse a JSON file."""
    content = read_text_file(filepath)
    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in file {filepath}: {e}")


def write_json_file(filepath: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, indent=indent, ensure_ascii=False)
    path.write_text(content, encoding="utf-8")


def get_file_extension(filepath: str) -> str:
    """Get the file extension (without the dot)."""
    return Path(filepath).suffix.lstrip(".")


def get_file_size(filepath: str) -> int:
    """Get the file size in bytes."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    return path.stat().st_size


def list_files(directory: str, extension: Optional[str] = None) -> List[str]:
    """List files in a directory, optionally filtered by extension."""
    path = Path(directory)
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not path.is_dir():
        raise ValueError(f"Path is not a directory: {directory}")
    files = []
    for item in path.iterdir():
        if item.is_file():
            if extension is None or item.suffix.lstrip(".") == extension:
                files.append(str(item))
    return sorted(files)


def ensure_directory(directory: str) -> str:
    """Ensure a directory exists, creating it if necessary."""
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return str(path.resolve())
