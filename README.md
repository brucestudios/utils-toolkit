# Utils Toolkit

A collection of useful Python utility functions for common programming tasks.

## Features

- String manipulation utilities
- File handling helpers
- Data processing functions
- Date and time utilities
- Validation functions
- Mathematical helpers

## Installation

```bash
pip install utils-toolkit
```

Or install from source:

```bash
pip install -e .
```

## Usage

```python
from utils_toolkit import string_utils, file_utils, data_utils, date_utils, validation, math_utils

# String utilities
result = string_utils.capitalize_words("hello world")
# Returns: "Hello World"

# File utilities
content = file_utils.read_file_safely("example.txt")

# Data processing
cleaned_data = data_utils.remove_duplicates([1, 2, 2, 3, 4, 4, 5])

# Date utilities
formatted_date = date_utils.format_date(datetime.now(), "%Y-%m-%d")

# Validation
is_valid_email = validation.is_email("test@example.com")

# Mathematical helpers
factorial_result = math_utils.factorial(5)
```

## Modules

### string_utils
- `capitalize_words(text)`: Capitalize first letter of each word
- `reverse_string(text)`: Reverse a string
- `is_palindrome(text)`: Check if string is palindrome
- `count_vowels(text)`: Count vowels in string
- `remove_whitespace(text)`: Remove all whitespace
- `truncate_string(text, max_length)`: Truncate string with ellipsis

### file_utils
- `read_file_safely(filepath)`: Read file with error handling
- `write_file_safely(filepath, content)`: Write file with error handling
- `file_exists(filepath)`: Check if file exists
- `get_file_size(filepath)`: Get file size in bytes
- `list_files(directory, extension=None)`: List files in directory
- `copy_file(source, destination)`: Copy file

### data_utils
- `remove_duplicates(items)`: Remove duplicates from list while preserving order
- `flatten_list(nested_list)`: Flatten nested list
- `chunk_list(items, chunk_size)`: Split list into chunks
- `find_duplicates(items)`: Find duplicate items
- `group_by(items, key_func)`: Group items by key function
- `sort_by_multiple_keys(items, keys)`: Sort by multiple keys

### date_utils
- `format_date(date, format_str)`: Format date object
- `parse_date(date_str, format_str)`: Parse date string
- `add_days(date, days)`: Add days to date
- `days_between(date1, date2)`: Calculate days between dates
- `is_weekend(date)`: Check if date is weekend
- `get_weekday_name(date)`: Get weekday name

### validation
- `is_email(email)`: Validate email format
- `is_url(url)`: Validate URL format
- `is_phone_number(phone)`: Validate phone number
- `is_strong_password(password)`: Check password strength
- `is_alpha(text)`: Check if string contains only letters
- `is_alphanumeric(text)`: Check if string is alphanumeric

### math_utils
- `factorial(n)`: Calculate factorial
- `fibonacci(n)`: Get nth Fibonacci number
- `is_prime(n)`: Check if number is prime
- `gcd(a, b)`: Calculate greatest common divisor
- `lcm(a, b)`: Calculate least common multiple
- `average(numbers)`: Calculate average
- `median(numbers)`: Calculate median
- `mode(numbers)`: Calculate mode

## Development

To install in development mode:

```bash
pip install -e .[dev]
```

To run tests:

```bash
pytest
```

To build package:

```bash
python -m build
```

## License

MIT License