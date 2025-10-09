# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.2] - 2025-01-09

### Added
- GitHub Actions workflow for automatic PyPI publishing
- Workflow dependency on CI completion before publishing
- Python 3.8 compatibility for package building

### Fixed
- Version format standardization across all files
- Improved workflow integration and quality assurance

## [0.1.1] - 2025-01-09

### Fixed
- Fixed GitHub Actions workflow triggers for releases and PR merges
- Improved test organization and immutability testing
- Applied consistent code formatting across all files

### Changed
- Updated version references across all files to 0.1.1

## [0.1.0] - 2025-01-09

### Added
- **Core URL Class** (`URL`)
  - Immutable URL objects with intuitive API
  - Support for all URL components: scheme, host, port, path, query, fragment
  - Method chaining for fluent URL manipulation
  - Protocol-relative URL support
  - Comprehensive validation and error handling

- **Query Parameters Class** (`QueryParams`)
  - Ordered multi-value query parameter support
  - Flexible input parsing (strings, dictionaries, iterables)
  - Immutable modification methods with method chaining
  - Comprehensive access methods (get, get_all, keys, values, items)

- **URL Path Class** (`URLPath`)
  - Path manipulation similar to `pathlib.Path`
  - Properties: name, stem, suffix, parent
  - Path joining with `/` operator
  - Absolute/relative path detection

- **Factory Functions**
  - `parse(url)` - Parse URL string into URL object
  - `join(base, *components)` - Join URL components

- **Custom Exception Hierarchy**
  - `URLParseError` - Base exception for all urlparse errors
  - `ParseError` - URL parsing failures
  - `ValidationError` - URL validation failures
  - `TypeError` - Type-related errors

- **Comprehensive Testing**
  - 111 unit tests covering all functionality
  - Integration tests for real-world scenarios
  - Edge case testing for robustness

- **Developer Experience**
  - Full type hints for Python 3.8+
  - Comprehensive docstrings
  - Makefile for common development tasks
  - GitHub Actions CI/CD pipeline
  - Code formatting with black and ruff

### Features
- **Clean API**: Intuitive, pathlib-style interface for URL manipulation
- **Immutable Design**: Thread-safe, predictable behavior
- **Method Chaining**: Fluent interface for complex URL operations
- **Robust Validation**: Comprehensive error handling with custom exceptions
- **Python 3.8+ Support**: Compatible with modern Python versions
- **Zero Dependencies**: No external dependencies required

### Example Usage
```python
from urlparse import URL, parse, join

# Create and manipulate URLs
url = URL("https://example.com/api/v1/users")
url = url.with_path("/api/v2/users").with_query({"page": 1, "limit": 10})

# Parse URLs
parsed = parse("https://api.example.com/search?q=python&type=code")

# Join URL components
base = URL("https://example.com")
joined = join(base, "api", "v1", "users")
```

### Technical Details
- **Parsing**: WHATWG URL Standard compliant parsing
- **Validation**: Strict validation for all URL components
- **Performance**: Optimized for common use cases
- **Memory**: Efficient memory usage with `__slots__`
- **Testing**: 100% test coverage for core functionality
