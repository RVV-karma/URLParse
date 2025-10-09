#!/usr/bin/env python3
"""
Test utilities and fixtures for urlparse tests
"""

import unittest
from typing import List, Tuple
from urlparse import URL, QueryParams, URLPath
from urlparse.exceptions import ParseError, ValidationError


class URLParseTestCase(unittest.TestCase):
    """Base test case with common utilities for urlparse tests"""

    def assertURLComponents(
        self,
        url: URL,
        scheme: str = "",
        host: str = "",
        port: int = None,
        path: str = "",
        query: str = "",
        fragment: str = "",
    ):
        """Assert URL components match expected values"""
        self.assertEqual(url.scheme, scheme)
        self.assertEqual(url.host, host)
        self.assertEqual(url.port, port)
        self.assertEqual(str(url.path), path)
        self.assertEqual(str(url.query), query)
        self.assertEqual(url.fragment, fragment)

    def assertQueryParamsEqual(
        self, query: QueryParams, expected: List[Tuple[str, str]]
    ):
        """Assert QueryParams contains expected key-value pairs"""
        self.assertEqual(list(query.items()), expected)

    def assertPathComponents(
        self, path: URLPath, segments: List[str], is_absolute: bool = False
    ):
        """Assert URLPath components match expected values"""
        self.assertEqual(path._segments, segments)
        self.assertEqual(path.is_absolute(), is_absolute)

    def assertRaisesParseError(self, func, *args, **kwargs):
        """Assert that a function raises ParseError or ValidationError"""
        with self.assertRaises((ParseError, ValidationError)):
            func(*args, **kwargs)

    def assertRaisesValidationError(self, func, *args, **kwargs):
        """Assert that a function raises ValidationError"""
        with self.assertRaises(ValidationError):
            func(*args, **kwargs)


# Test data constants
VALID_URLS = [
    "https://example.com",
    "https://example.com:8080",
    "https://example.com/path",
    "https://example.com/path/to/file",
    "https://example.com/path?query=value",
    "https://example.com/path?query=value#fragment",
    "https://example.com/path?q1=v1&q2=v2#frag",
    "//example.com/path",
    "/path/to/file",
    "path/to/file",
    "?query=value",
    "#fragment",
]

INVALID_URLS = [
    "",  # Empty URL
    "123invalid://example.com",  # Invalid scheme
    "https://example.com:99999",  # Invalid port
    "https://example.com//path",  # Double slash in path
    "https://example.com///path",  # Multiple slashes
]

VALID_QUERY_STRINGS = [
    "",
    "key=value",
    "key1=value1&key2=value2",
    "key=value1&key=value2",  # Multi-value
    "key",  # Key without value
    "key1&key2=value",  # Mixed
]

INVALID_QUERY_STRINGS = [
    "=value",  # Empty key
    "key==value",  # Multiple equals
]

VALID_PATHS = [
    "",
    "/",
    "/path",
    "/path/to/file",
    "path",
    "path/to/file",
    "file.txt",
    "/path/to/file.txt",
]

INVALID_PATHS = [
    "//path",  # Double slash
    "///path",  # Multiple slashes
    "path//file",  # Double slash in middle
    "path//",  # Double slash at end
]
