"""
String utility functions for text manipulation.
"""


def reverse_string(text: str) -> str:
    """Reverse a string."""
    return text[::-1]


def count_words(text: str) -> int:
    """Count the number of words in a string."""
    return len(text.split())


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word."""
    return text.title()


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome (ignoring spaces and case)."""
    clean_text = text.replace(" ", "").lower()
    return clean_text == clean_text[::-1]


def remove_vowels(text: str) -> str:
    """Remove all vowels from a string."""
    vowels = "aeiouAEIOU"
    return "".join(char for char in text if char not in vowels)

