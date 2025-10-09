#!/usr/bin/env python3
"""
Tests for URL class
"""

import unittest
from tests.conftest import URLParseTestCase, INVALID_URLS
from urlparse import URL, QueryParams, URLPath, parse, join


class TestURLCreation(URLParseTestCase):
    """Test URL creation from various inputs"""

    def test_create_from_string(self):
        """Test URL creation from string"""
        url = URL("https://example.com/path?query=value#fragment")
        self.assertURLComponents(
            url,
            scheme="https",
            host="example.com",
            path="/path",
            query="query=value",
            fragment="fragment",
        )

    def test_create_from_url_object(self):
        """Test URL creation from another URL object"""
        original = URL("https://example.com/path")
        copy = URL(original)
        self.assertEqual(str(original), str(copy))
        self.assertIsNot(original, copy)  # Should be different objects

    def test_create_protocol_relative(self):
        """Test protocol-relative URLs"""
        url = URL("//example.com/path")
        self.assertURLComponents(url, host="example.com", path="/path")
        self.assertFalse(url.is_absolute())

    def test_create_relative_path(self):
        """Test relative path URLs"""
        url = URL("/path/to/file")
        self.assertURLComponents(url, path="/path/to/file")
        self.assertFalse(url.is_absolute())

    def test_create_query_only(self):
        """Test query-only URLs"""
        url = URL("?query=value")
        self.assertURLComponents(url, query="query=value")

    def test_create_fragment_only(self):
        """Test fragment-only URLs"""
        url = URL("#fragment")
        self.assertURLComponents(url, fragment="fragment")

    def test_invalid_urls(self):
        """Test invalid URL handling"""
        for invalid_url in INVALID_URLS:
            with self.subTest(url=invalid_url):
                self.assertRaisesParseError(URL, invalid_url)


class TestURLProperties(URLParseTestCase):
    """Test URL property access"""

    def setUp(self):
        self.url = URL("https://example.com:8080/path/to/file?query=value#fragment")

    def test_scheme_property(self):
        """Test scheme property"""
        self.assertEqual(self.url.scheme, "https")

    def test_host_property(self):
        """Test host property"""
        self.assertEqual(self.url.host, "example.com")

    def test_port_property(self):
        """Test port property"""
        self.assertEqual(self.url.port, 8080)

    def test_path_property(self):
        """Test path property returns URLPath"""
        path = self.url.path
        self.assertIsInstance(path, URLPath)
        self.assertEqual(str(path), "/path/to/file")

    def test_query_property(self):
        """Test query property returns QueryParams"""
        query = self.url.query
        self.assertIsInstance(query, QueryParams)
        self.assertEqual(str(query), "query=value")

    def test_fragment_property(self):
        """Test fragment property"""
        self.assertEqual(self.url.fragment, "fragment")

    def test_string_representation(self):
        """Test string representation"""
        expected = "https://example.com:8080/path/to/file?query=value#fragment"
        self.assertEqual(str(self.url), expected)

    def test_repr_representation(self):
        """Test repr representation"""
        repr_str = repr(self.url)
        self.assertIn("URL(", repr_str)
        self.assertIn(
            "https://example.com:8080/path/to/file?query=value#fragment", repr_str
        )


class TestURLModification(URLParseTestCase):
    """Test URL modification methods"""

    def setUp(self):
        self.url = URL("https://example.com/path")

    def test_with_scheme(self):
        """Test with_scheme method"""
        new_url = self.url.with_scheme("http")
        self.assertURLComponents(
            new_url, scheme="http", host="example.com", path="/path"
        )
        self.assertIsNot(self.url, new_url)  # Should be different objects

    def test_with_host(self):
        """Test with_host method"""
        new_url = self.url.with_host("api.example.com")
        self.assertURLComponents(
            new_url, scheme="https", host="api.example.com", path="/path"
        )

    def test_with_port(self):
        """Test with_port method"""
        new_url = self.url.with_port(8080)
        self.assertURLComponents(
            new_url, scheme="https", host="example.com", port=8080, path="/path"
        )

        # Test removing port
        no_port = new_url.with_port(None)
        self.assertURLComponents(
            no_port, scheme="https", host="example.com", port=None, path="/path"
        )

    def test_with_path(self):
        """Test with_path method"""
        new_url = self.url.with_path("/new/path")
        self.assertURLComponents(
            new_url, scheme="https", host="example.com", path="/new/path"
        )

        # Test with URLPath object
        from urlparse import URLPath

        path_obj = URLPath("/path/object")
        new_url2 = self.url.with_path(path_obj)
        self.assertURLComponents(
            new_url2, scheme="https", host="example.com", path="/path/object"
        )

    def test_with_query(self):
        """Test with_query method"""
        new_url = self.url.with_query("new=query")
        self.assertURLComponents(
            new_url, scheme="https", host="example.com", path="/path", query="new=query"
        )

        # Test with dict
        new_url2 = self.url.with_query({"key": "value"})
        self.assertURLComponents(
            new_url2,
            scheme="https",
            host="example.com",
            path="/path",
            query="key=value",
        )

    def test_with_fragment(self):
        """Test with_fragment method"""
        new_url = self.url.with_fragment("new-fragment")
        self.assertURLComponents(
            new_url,
            scheme="https",
            host="example.com",
            path="/path",
            fragment="new-fragment",
        )

    def test_modification_chaining(self):
        """Test method chaining"""
        new_url = (
            self.url.with_scheme("http")
            .with_host("api.example.com")
            .with_port(8080)
            .with_path("/api/v1")
            .with_query("format=json")
            .with_fragment("docs")
        )

        self.assertURLComponents(
            new_url,
            scheme="http",
            host="api.example.com",
            port=8080,
            path="/api/v1",
            query="format=json",
            fragment="docs",
        )

    def test_invalid_modifications(self):
        """Test invalid modification parameters"""
        # Invalid scheme
        self.assertRaisesValidationError(self.url.with_scheme, "123invalid")

        # Invalid port
        self.assertRaisesValidationError(self.url.with_port, 99999)
        self.assertRaisesValidationError(self.url.with_port, -1)

        # Invalid host
        self.assertRaisesValidationError(self.url.with_host, "invalid@host")


class TestURLPathOperations(URLParseTestCase):
    """Test URL path operations"""

    def setUp(self):
        self.url = URL("https://example.com/path")

    def test_truediv_operator(self):
        """Test / operator for path joining"""
        new_url = self.url / "subpath"
        self.assertURLComponents(
            new_url, scheme="https", host="example.com", path="/path/subpath"
        )

        # Test chaining
        new_url2 = self.url / "subpath" / "file.txt"
        self.assertURLComponents(
            new_url2, scheme="https", host="example.com", path="/path/subpath/file.txt"
        )

        # Test with absolute path
        new_url3 = self.url / "/absolute"
        self.assertURLComponents(
            new_url3, scheme="https", host="example.com", path="/absolute"
        )

    def test_truediv_with_string(self):
        """Test / operator with string"""
        new_url = self.url / "string"
        self.assertURLComponents(
            new_url, scheme="https", host="example.com", path="/path/string"
        )

    def test_truediv_with_urlpath(self):
        """Test / operator with URLPath"""
        from urlparse import URLPath

        path_obj = URLPath("urlpath")
        new_url = self.url / path_obj
        self.assertURLComponents(
            new_url, scheme="https", host="example.com", path="/path/urlpath"
        )


class TestURLValidation(URLParseTestCase):
    """Test URL validation methods"""

    def test_is_valid(self):
        """Test is_valid method"""
        # Valid URLs
        valid_urls = [
            "https://example.com",
            "http://example.com/path",
            "/path/to/file",
            "//example.com",
            "?query=value",
            "#fragment",
        ]

        for url_str in valid_urls:
            with self.subTest(url=url_str):
                url = URL(url_str)
                self.assertTrue(url.is_valid(), f"URL should be valid: {url_str}")

    def test_is_absolute(self):
        """Test is_absolute method"""
        # Absolute URLs (have both scheme and host)
        absolute_urls = [
            "https://example.com",
            "http://example.com/path",
            "ftp://example.com:21",
        ]

        for url_str in absolute_urls:
            with self.subTest(url=url_str):
                url = URL(url_str)
                self.assertTrue(url.is_absolute(), f"URL should be absolute: {url_str}")

        # Non-absolute URLs
        non_absolute_urls = [
            "/path/to/file",
            "//example.com",
            "path/to/file",
            "?query=value",
            "#fragment",
        ]

        for url_str in non_absolute_urls:
            with self.subTest(url=url_str):
                url = URL(url_str)
                self.assertFalse(
                    url.is_absolute(), f"URL should not be absolute: {url_str}"
                )


class TestURLParsing(URLParseTestCase):
    """Test URL parsing logic"""

    def test_scheme_parsing(self):
        """Test scheme parsing"""
        url = URL("https://example.com")
        self.assertEqual(url.scheme, "https")

        url2 = URL("http://example.com")
        self.assertEqual(url2.scheme, "http")

        url3 = URL("ftp://example.com")
        self.assertEqual(url3.scheme, "ftp")

    def test_authority_parsing(self):
        """Test authority (host:port) parsing"""
        url = URL("https://example.com")
        self.assertEqual(url.host, "example.com")
        self.assertIsNone(url.port)

        url2 = URL("https://example.com:8080")
        self.assertEqual(url2.host, "example.com")
        self.assertEqual(url2.port, 8080)

    def test_path_parsing(self):
        """Test path parsing"""
        url = URL("https://example.com/path/to/file")
        self.assertEqual(str(url.path), "/path/to/file")

        url2 = URL("https://example.com/")
        self.assertEqual(str(url2.path), "/")

        url3 = URL("https://example.com")
        self.assertEqual(str(url3.path), "")

    def test_query_parsing(self):
        """Test query parsing"""
        url = URL("https://example.com?key=value")
        self.assertEqual(str(url.query), "key=value")

        url2 = URL("https://example.com?key1=value1&key2=value2")
        self.assertEqual(str(url2.query), "key1=value1&key2=value2")

    def test_fragment_parsing(self):
        """Test fragment parsing"""
        url = URL("https://example.com#fragment")
        self.assertEqual(url.fragment, "fragment")

        url2 = URL("https://example.com#fragment-with-dashes")
        self.assertEqual(url2.fragment, "fragment-with-dashes")


class TestURLFactoryFunctions(URLParseTestCase):
    """Test URL factory functions"""

    def test_parse_function(self):
        """Test parse factory function"""
        url = parse("https://example.com/path")
        self.assertIsInstance(url, URL)
        self.assertURLComponents(url, scheme="https", host="example.com", path="/path")

    def test_join_function(self):
        """Test join factory function"""
        base = parse("https://example.com/api")
        joined = join(base, "v1", "users")
        self.assertURLComponents(
            joined, scheme="https", host="example.com", path="/api/v1/users"
        )


if __name__ == "__main__":
    unittest.main()
