"""Unit tests for src.utils.file_utils module."""

import json
import os
import tempfile

import pytest

from src.utils.file_utils import (
    ensure_directory,
    get_file_extension,
    get_file_size,
    list_files,
    read_json_file,
    read_text_file,
    write_json_file,
    write_text_file,
)


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as d:
        yield d


@pytest.fixture
def tmp_file(tmp_dir):
    """Create a temporary text file for testing."""
    filepath = os.path.join(tmp_dir, "test.txt")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("hello world")
    return filepath


class TestReadTextFile:
    def test_read_existing_file(self, tmp_file):
        assert read_text_file(tmp_file) == "hello world"

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_text_file("/nonexistent/path/file.txt")

    def test_path_is_directory(self, tmp_dir):
        with pytest.raises(ValueError):
            read_text_file(tmp_dir)


class TestWriteTextFile:
    def test_write_new_file(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "output.txt")
        write_text_file(filepath, "test content")
        with open(filepath, encoding="utf-8") as f:
            assert f.read() == "test content"

    def test_write_creates_directories(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "sub", "dir", "output.txt")
        write_text_file(filepath, "nested content")
        with open(filepath, encoding="utf-8") as f:
            assert f.read() == "nested content"

    def test_type_error(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "output.txt")
        with pytest.raises(TypeError):
            write_text_file(filepath, 123)


class TestReadJsonFile:
    def test_read_valid_json(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "data.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump({"key": "value"}, f)
        assert read_json_file(filepath) == {"key": "value"}

    def test_read_invalid_json(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "bad.json")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("not valid json{{{")
        with pytest.raises(ValueError):
            read_json_file(filepath)

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_json_file("/nonexistent/data.json")


class TestWriteJsonFile:
    def test_write_json(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "output.json")
        data = {"name": "test", "values": [1, 2, 3]}
        write_json_file(filepath, data)
        with open(filepath, encoding="utf-8") as f:
            assert json.load(f) == data

    def test_write_creates_directories(self, tmp_dir):
        filepath = os.path.join(tmp_dir, "sub", "output.json")
        write_json_file(filepath, [1, 2, 3])
        with open(filepath, encoding="utf-8") as f:
            assert json.load(f) == [1, 2, 3]


class TestGetFileExtension:
    def test_python_file(self):
        assert get_file_extension("script.py") == "py"

    def test_json_file(self):
        assert get_file_extension("data.json") == "json"

    def test_no_extension(self):
        assert get_file_extension("Makefile") == ""

    def test_multiple_dots(self):
        assert get_file_extension("archive.tar.gz") == "gz"


class TestGetFileSize:
    def test_existing_file(self, tmp_file):
        size = get_file_size(tmp_file)
        assert size == 11  # "hello world" = 11 bytes

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            get_file_size("/nonexistent/file.txt")


class TestListFiles:
    def test_list_all_files(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        files = list_files(tmp_dir)
        assert len(files) == 3

    def test_empty_directory(self, tmp_dir):
        empty = os.path.join(tmp_dir, "empty")
        os.makedirs(empty)
        assert list_files(empty) == []

    def test_directory_with_only_subdirs(self, tmp_dir):
        parent = os.path.join(tmp_dir, "parent")
        os.makedirs(os.path.join(parent, "child1"))
        os.makedirs(os.path.join(parent, "child2"))
        assert list_files(parent) == []

    def test_filter_by_extension(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        files = list_files(tmp_dir, extension="txt")
        assert len(files) == 2

    def test_directory_not_found(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/dir")

    def test_path_is_not_directory(self, tmp_file):
        with pytest.raises(ValueError):
            list_files(tmp_file)


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_dir):
        new_dir = os.path.join(tmp_dir, "new_subdir")
        result = ensure_directory(new_dir)
        assert os.path.isdir(result)

    def test_existing_directory(self, tmp_dir):
        result = ensure_directory(tmp_dir)
        assert os.path.isdir(result)

    def test_nested_directories(self, tmp_dir):
        new_dir = os.path.join(tmp_dir, "a", "b", "c")
        result = ensure_directory(new_dir)
        assert os.path.isdir(result)
