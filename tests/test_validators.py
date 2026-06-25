"""Unit tests for src.utils.validators module."""

import pytest

from src.utils.validators import (
    is_in_range,
    is_non_empty_string,
    is_strong_password,
    is_valid_email,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_subdomain(self):
        assert is_valid_email("user@sub.example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_valid_with_port(self):
        assert is_valid_url("http://example.com:8080") is True

    def test_invalid_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(123)


class TestIsValidIpv4:
    def test_valid_ip(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_valid_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_too_many_octets(self):
        assert is_valid_ipv4("1.2.3.4.5") is False

    def test_invalid_too_few_octets(self):
        assert is_valid_ipv4("1.2.3") is False

    def test_invalid_octet_too_high(self):
        assert is_valid_ipv4("256.1.1.1") is False

    def test_invalid_leading_zero(self):
        assert is_valid_ipv4("01.1.1.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ipv4("abc.1.1.1") is False

    def test_empty_string(self):
        assert is_valid_ipv4("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ipv4(123)


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Sh0rt!") is False

    def test_no_uppercase(self):
        assert is_strong_password("lowercase1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("UPPERCASE1!") is False

    def test_no_digit(self):
        assert is_strong_password("NoDigits!!") is False

    def test_no_special(self):
        assert is_strong_password("NoSpecial1") is False

    def test_empty_string(self):
        assert is_strong_password("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(123)


class TestIsValidPhone:
    def test_ten_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_with_country_code(self):
        assert is_valid_phone("1-555-123-4567") is True

    def test_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_with_plus(self):
        assert is_valid_phone("+1 555 123 4567") is True

    def test_too_short(self):
        assert is_valid_phone("12345") is False

    def test_too_long(self):
        assert is_valid_phone("123456789012") is False

    def test_empty_string(self):
        assert is_valid_phone("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(123)


class TestIsInRange:
    def test_within_range(self):
        assert is_in_range(5, 0, 10) is True

    def test_at_min(self):
        assert is_in_range(0, 0, 10) is True

    def test_at_max(self):
        assert is_in_range(10, 0, 10) is True

    def test_below_min(self):
        assert is_in_range(-1, 0, 10) is False

    def test_above_max(self):
        assert is_in_range(11, 0, 10) is False

    def test_incomparable_types(self):
        with pytest.raises(TypeError):
            is_in_range("a", 0, 10)


class TestIsNonEmptyString:
    def test_non_empty(self):
        assert is_non_empty_string("hello") is True

    def test_empty_string(self):
        assert is_non_empty_string("") is False

    def test_whitespace_only(self):
        assert is_non_empty_string("   ") is False

    def test_not_a_string(self):
        assert is_non_empty_string(123) is False

    def test_none(self):
        assert is_non_empty_string(None) is False
