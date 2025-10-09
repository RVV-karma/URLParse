# urlparse API Reference

## Overview

This API reference documents all public classes, methods, and functions in the `urlparse` library.

**Import Statement:**
```python
from urlparse import URL, QueryParams, URLPath, parse, join
from urlparse import URLParseError, ParseError, ValidationError, TypeError
```

**Type Imports:**
```python
from typing import Union, List, Tuple, Optional
```

**Exception Imports:**
```python
from urlparse import URLParseError, ParseError, ValidationError, TypeError
```

The `urlparse` library provides a clean, immutable API for URL manipulation. This document covers all public classes, methods, and functions.

## Exception Hierarchy

The `urlparse` library uses only custom exceptions, never built-in Python exceptions:

- **`URLParseError`**: Base exception for all urlparse errors
- **`ParseError`**: Raised when URL parsing fails
- **`ValidationError`**: Raised when URL validation fails  
- **`TypeError`**: Raised when incorrect types are provided

All exceptions inherit from `URLParseError` and provide additional context through their attributes.

## Core Classes

### URL

The main class for representing and manipulating URLs.

#### Constructor

```python
URL(url: str | URL) -> URL
```

Creates a new URL object from a string or another URL object.

**Parameters:**
- `url` (str | URL): The URL string or URL object to parse

**Raises:**
- `ParseError`: If the URL cannot be parsed
- `ValidationError`: If the URL components are invalid

**Example:**
```python
url = URL("https://example.com/api/users")
```

#### Properties

##### scheme
```python
scheme: str | None
```
The URL scheme (e.g., "https", "http", "ftp").

##### host
```python
host: str | None
```
The URL hostname (e.g., "example.com").

##### port
```python
port: int | None
```
The URL port number (e.g., 8080, 443).

##### path
```python
path: URLPath
```
The URL path as a URLPath object.

##### query
```python
query: QueryParams
```
The URL query parameters as a QueryParams object.

##### fragment
```python
fragment: str
```
The URL fragment (the part after #).

#### Methods

##### with_scheme
```python
with_scheme(scheme: str) -> URL
```
Returns a new URL with the specified scheme.

**Parameters:**
- `scheme` (str): The new scheme

**Returns:**
- `URL`: A new URL object with the updated scheme

**Raises:**
- `ValidationError`: If the scheme is invalid

##### with_host
```python
with_host(host: str) -> URL
```
Returns a new URL with the specified host.

**Parameters:**
- `host` (str): The new host

**Returns:**
- `URL`: A new URL object with the updated host

**Raises:**
- `ValidationError`: If the host is invalid

##### with_port
```python
with_port(port: int | None) -> URL
```
Returns a new URL with the specified port.

**Parameters:**
- `port` (int | None): The new port (None to remove port)

**Returns:**
- `URL`: A new URL object with the updated port

**Raises:**
- `ValidationError`: If the port is invalid

##### with_path
```python
with_path(path: str | URLPath) -> URL
```
Returns a new URL with the specified path.

**Parameters:**
- `path` (str | URLPath): The new path

**Returns:**
- `URL`: A new URL object with the updated path

**Raises:**
- `ValidationError`: If the path is invalid

##### with_query
```python
with_query(query: Union[str, dict, QueryParams, None]) -> URL
```
Returns a new URL with the specified query parameters.

**Parameters:**
- `query` (Union[str, dict, QueryParams, None]): The new query parameters

**Returns:**
- `URL`: A new URL object with the updated query

**Raises:**
- `TypeError`: If the query type is invalid
- `ValueError`: If the query string is malformed

##### with_fragment
```python
with_fragment(fragment: str) -> URL
```
Returns a new URL with the specified fragment.

**Parameters:**
- `fragment` (str): The new fragment

**Returns:**
- `URL`: A new URL object with the updated fragment

##### __truediv__
```python
__truediv__(other: str | URLPath) -> URL
```
Joins the URL path with another path component.

**Parameters:**
- `other` (str | URLPath): The path component to join

**Returns:**
- `URL`: A new URL object with the joined path

**Example:**
```python
url = URL("https://example.com/api") / "users" / "123"
```

##### is_valid
```python
is_valid() -> bool
```
Checks if the URL is valid.

**Returns:**
- `bool`: True if the URL is valid, False otherwise

##### is_absolute
```python
is_absolute() -> bool
```
Checks if the URL is absolute (has a scheme).

**Returns:**
- `bool`: True if the URL is absolute, False otherwise

##### __str__
```python
__str__() -> str
```
Returns the string representation of the URL.

**Returns:**
- `str`: The complete URL string

##### __repr__
```python
__repr__() -> str
```
Returns the developer representation of the URL.

**Returns:**
- `str`: A string that can be used to recreate the URL object

### QueryParams

A class for handling URL query parameters with support for multi-value parameters.

#### Constructor

```python
QueryParams(query: str | dict | None = None) -> QueryParams
```

Creates a new QueryParams object.

**Parameters:**
- `query` (str | dict | None): Query string, dictionary, or None

**Raises:**
- `TypeError`: If the query type is invalid
- `ValueError`: If the query string is malformed

**Example:**
```python
# From string
query = QueryParams("page=1&sort=name")

# From dictionary
query = QueryParams({"page": "1", "sort": "name"})

# Empty
query = QueryParams()
```

#### Methods

##### get
```python
get(key: str, default: Union[str, None] = None) -> Union[str, None]
```
Gets the first value for a key.

**Parameters:**
- `key` (str): The parameter key
- `default` (Union[str, None]): Default value if key not found

**Returns:**
- `Union[str, None]`: The first value or default

##### get_all
```python
get_all(key: str) -> List[str]
```
Gets all values for a key.

**Parameters:**
- `key` (str): The parameter key

**Returns:**
- `List[str]`: List of all values for the key

##### keys
```python
keys() -> List[str]
```
Gets all parameter keys.

**Returns:**
- `List[str]`: List of all keys

##### values
```python
values() -> List[str]
```
Gets all parameter values.

**Returns:**
- `List[str]`: List of all values

##### items
```python
items() -> List[Tuple[str, str]]
```
Gets all key-value pairs.

**Returns:**
- `List[Tuple[str, str]]`: List of (key, value) tuples

##### add
```python
add(key: str, value: str) -> QueryParams
```
Adds a new parameter (preserves existing values).

**Parameters:**
- `key` (str): The parameter key
- `value` (str): The parameter value

**Returns:**
- `QueryParams`: A new QueryParams object

**Raises:**
- `TypeError`: If key or value is not a string
- `ValueError`: If key or value is invalid

##### set
```python
set(key: str, value: str) -> QueryParams
```
Sets a parameter value (replaces existing values).

**Parameters:**
- `key` (str): The parameter key
- `value` (str): The parameter value

**Returns:**
- `QueryParams`: A new QueryParams object

**Raises:**
- `TypeError`: If key or value is not a string
- `ValueError`: If key or value is invalid

##### remove
```python
remove(key: str) -> QueryParams
```
Removes all values for a key.

**Parameters:**
- `key` (str): The parameter key

**Returns:**
- `QueryParams`: A new QueryParams object

##### with_
```python
with_(**kwargs) -> QueryParams
```
Creates a new QueryParams with additional parameters.

**Parameters:**
- `**kwargs`: Additional parameters to add

**Returns:**
- `QueryParams`: A new QueryParams object

**Example:**
```python
new_query = query.with_(page="2", limit="10")
```

##### __len__
```python
__len__() -> int
```
Gets the number of key-value pairs.

**Returns:**
- `int`: Number of parameters

##### __bool__
```python
__bool__() -> bool
```
Checks if there are any parameters.

**Returns:**
- `bool`: True if there are parameters, False otherwise

##### __str__
```python
__str__() -> str
```
Returns the query string representation.

**Returns:**
- `str`: The query string

##### __repr__
```python
__repr__() -> str
```
Returns the developer representation.

**Returns:**
- `str`: A string that can be used to recreate the object

### URLPath

A class for handling URL paths with file-like operations.

#### Constructor

```python
URLPath(path: str | URLPath) -> URLPath
```

Creates a new URLPath object.

**Parameters:**
- `path` (str | URLPath): The path string or URLPath object

**Raises:**
- `ValidationError`: If the path contains double slashes

**Example:**
```python
path = URLPath("/api/users/123")
```

#### Properties

##### name
```python
name: str
```
The final component of the path.

##### stem
```python
stem: str
```
The path without the final suffix.

##### suffix
```python
suffix: str
```
The final suffix of the path.

##### parent
```python
parent: URLPath
```
The parent path.

#### Methods

##### with_name
```python
with_name(name: str) -> URLPath
```
Returns a new URLPath with the specified name.

**Parameters:**
- `name` (str): The new name

**Returns:**
- `URLPath`: A new URLPath object

**Raises:**
- `TypeError`: If name is not a string
- `ValidationError`: If name is invalid

##### with_suffix
```python
with_suffix(suffix: str) -> URLPath
```
Returns a new URLPath with the specified suffix.

**Parameters:**
- `suffix` (str): The new suffix

**Returns:**
- `URLPath`: A new URLPath object

**Raises:**
- `TypeError`: If suffix is not a string
- `ValidationError`: If suffix is invalid

##### __truediv__
```python
__truediv__(other: str | URLPath) -> URLPath
```
Joins the path with another path component.

**Parameters:**
- `other` (str | URLPath): The path component to join

**Returns:**
- `URLPath`: A new URLPath object

**Example:**
```python
path = URLPath("/api") / "users" / "123"
```

##### is_absolute
```python
is_absolute() -> bool
```
Checks if the path is absolute (starts with /).

**Returns:**
- `bool`: True if the path is absolute, False otherwise

##### is_relative
```python
is_relative() -> bool
```
Checks if the path is relative (does not start with /).

**Returns:**
- `bool`: True if the path is relative, False otherwise

##### __str__
```python
__str__() -> str
```
Returns the string representation of the path.

**Returns:**
- `str`: The path string

##### __repr__
```python
__repr__() -> str
```
Returns the developer representation of the path.

**Returns:**
- `str`: A string that can be used to recreate the object

## Factory Functions

### parse

```python
parse(url: str) -> URL
```

Parses a URL string and returns a URL object.

**Parameters:**
- `url` (str): The URL string to parse

**Returns:**
- `URL`: A URL object

**Raises:**
- `ParseError`: If the URL cannot be parsed
- `ValidationError`: If the URL components are invalid

**Example:**
```python
url = parse("https://example.com/api")
```

### join

```python
join(base: URL, *components) -> URL
```

Joins a base URL with path components.

**Parameters:**
- `base` (URL): The base URL
- `*components`: Path components to join

**Returns:**
- `URL`: A new URL with joined components

**Example:**
```python
url = join(parse("https://api.example.com"), "v1", "users", "123")
```

## Exceptions

### URLParseError

Base exception for all URL parsing errors.

### ParseError

Raised when a URL cannot be parsed.

### ValidationError

Raised when URL components fail validation.

## Type Hints

The library uses comprehensive type hints for better IDE support and type checking:

```python
from typing import Union, Optional, List, Tuple, Dict, Any
from collections.abc import Iterable

# URL components
scheme: Optional[str]
host: Optional[str]
port: Optional[int]
path: URLPath
query: QueryParams
fragment: str

# Query parameter values
query_value: Union[str, Iterable[str]]
```

## Error Handling

The library provides comprehensive error handling:

- **ParseError**: For URL parsing failures
- **ValidationError**: For invalid URL components
- **TypeError**: For incorrect parameter types
- **ValueError**: For invalid parameter values

All errors include descriptive messages to help with debugging.

## Examples

### Basic Usage

```python
from urlparse import URL, parse, join

# Create URL
url = URL("https://example.com/api/users?page=1")

# Access components
print(url.scheme)    # "https"
print(url.host)      # "example.com"
print(url.path)      # URLPath("/api/users")
print(url.query)     # QueryParams("page=1")

# Modify URL
new_url = url.with_host("api.example.com").with_port(8080)
print(new_url)       # "https://api.example.com:8080/api/users?page=1"

# Path operations
path = new_url / "123" / "profile"
print(path)          # "https://api.example.com:8080/api/users/123/profile"
```

### Query Parameters

```python
from urlparse import URL

url = URL("https://api.example.com/search?q=python&category=web&tag=api&tag=rest")

# Access parameters
query = url.query
print(query.get("q"))           # "python"
print(query.get_all("tag"))     # ["api", "rest"]

# Modify parameters
new_query = query.add("page", "2").set("q", "javascript")
print(new_query)                # "q=javascript&category=web&tag=api&tag=rest&page=2"
```

### Path Operations

```python
from urlparse import URL

url = URL("https://example.com/docs/guide.pdf")

# Path properties
path = url.path
print(path.name)        # "guide.pdf"
print(path.stem)        # "guide"
print(path.suffix)      # ".pdf"
print(path.parent)      # URLPath("/docs")

# Path modification
new_path = path.with_name("tutorial.pdf")
print(new_path)         # URLPath("/docs/tutorial.pdf")
```
