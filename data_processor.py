"""
Data processing utilities for working with lists and collections.
"""
from typing import List, Dict, Any


def find_average(numbers: List[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)


def find_max_min(numbers: List[float]) -> Dict[str, float]:
    """Find the maximum and minimum values in a list."""
    if not numbers:
        raise ValueError("Cannot find max/min of empty list")
    return {"max": max(numbers), "min": min(numbers)}


def filter_even_numbers(numbers: List[int]) -> List[int]:
    """Filter and return only even numbers from a list."""
    return [num for num in numbers if num % 2 == 0]


def sort_by_length(strings: List[str]) -> List[str]:
    """Sort a list of strings by their length."""
    return sorted(strings, key=len)


def group_by_first_letter(words: List[str]) -> Dict[str, List[str]]:
    """Group words by their first letter."""
    grouped: Dict[str, List[str]] = {}
    for word in words:
        if word:
            first_letter = word[0].upper()
            if first_letter not in grouped:
                grouped[first_letter] = []
            grouped[first_letter].append(word)
    return grouped

