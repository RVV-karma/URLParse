# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.5] - 10-10-2025

### Fixed
- **Workflow Integration** - Removed separate publish.yml and integrated publishing into ci.yml
- **Publish Dependencies** - Fixed publish job to wait for ci_test completion using needs dependency
- **Release Trigger** - Simplified workflow to only run publish on release published events

## [1.0.4] - 10-10-2025

### Fixed
- **Publish Workflow** - Fixed check name to match CI job name (ci_test)
- **Workflow Timing** - Optimized wait interval to 10 seconds and timeout to 10 minutes
- **CI Job Naming** - Renamed CI job from 'test' to 'ci_test' for clarity

## [1.0.3] - 10-10-2025

### Fixed
- **Publish Workflow** - Fixed publish workflow to wait for CI completion before publishing to PyPI
- **Workflow Dependencies** - Ensured PyPI publishing only happens after all tests pass

## [1.0.2] - 10-10-2025

### Changed
- **Author Name** - Updated author name from "Rahul Vinod Vishwakarma" to "Rahul Vishwakarma"

## [1.0.1] - 10-10-2025

### Fixed
- **CI Workflow** - Fixed CI workflow to run on tag pushes
- **Workflow Triggers** - Added tag push triggers to ensure CI runs on releases

## [1.0.0] - 10-10-2025

### Added
- **Stable Release** - First stable release of urlops
- **Complete API** - All core functionality implemented and tested
- **100% Test Coverage** - Comprehensive test suite with full coverage
- **Production Ready** - Stable API suitable for production use
- **PyPI Publishing** - Automated publishing to PyPI via GitHub Actions
- **Comprehensive Documentation** - Complete API reference and usage examples

### Changed
- **Version Bump** - Moved from 0.1.2 to 1.0.0 for stable release
- **Development Status** - Updated from Alpha to Stable
- **Repository Name** - Renamed from urlparse to urlops to avoid conflicts

### Fixed
- **Package Naming** - Resolved conflict with Python standard library urlparse module
- **All Tests Passing** - 139 tests passing with 100% coverage
- **Code Quality** - All linting and formatting checks passing

## [0.1.2] - 09-10-2025

### Added
- GitHub Actions workflow for automatic PyPI publishing
- Workflow dependency on CI completion before publishing
- Python 3.8 compatibility for package building

### Fixed
- Version format standardization across all files
- Improved workflow integration and quality assurance

## [0.1.1] - 09-10-2025

### Fixed
- Fixed GitHub Actions workflow triggers for releases and PR merges
- Improved test organization and immutability testing
- Applied consistent code formatting across all files

### Changed
- Updated version references across all files to 0.1.1

## [0.1.0] - 09-10-2025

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
  - `URLParseError` - Base exception for all urlops errors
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
from urlops import URL, parse, join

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
