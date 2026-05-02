# Utils Toolkit

A lightweight Python utility library providing helpful functions for common development tasks.

## Features

- String manipulation helpers
- File and path utilities
- Date/time formatting helpers
- Simple data validation
- No external dependencies

## Installation

```bash
pip install utils-toolkit
```

## Usage

```python
from utils_toolkit.helpers import slugify, ensure_dir, format_timestamp

# Create a URL-friendly slug
slug = slugify("Hello World! 2023")
print(slug)  # hello-world-2023

# Ensure a directory exists
ensure_dir("output/logs")

# Format a timestamp
ts = format_timestamp()
print(ts)  # 2023-10-05 14:30:00
```

## API Reference

### `slugify(text: str, separator: str = "-") -> str`
Convert a string to a URL-friendly slug.

### `ensure_dir(path: Union[str, Path]) -> Path`
Ensure a directory exists, creating it if necessary. Returns the Path object.

### `format_timestamp(fmt: str = "%Y-%m-%d %H:%M:%S") -> str`
Return the current timestamp formatted according to `fmt`.

### `read_file_lines(path: Union[str, Path]) -> List[str]`
Read all lines from a file, stripping newline characters.

### `write_file_lines(path: Union[str, Path], lines: Iterable[str]) -> None`
Write lines to a file, each followed by a newline.

## Development

### Running Tests

```bash
pip install pytest
pytest
```

### Building

```bash
pip install build
python -m build
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.