"""
Main entry point for the Python project.
Demonstrates usage of calculator, string_utils, data_processor, and math_utils modules.
"""
from calculator import add, subtract, multiply, divide, power
from string_utils import reverse_string, count_words, capitalize_words, is_palindrome, remove_vowels
from data_processor import find_average, find_max_min, filter_even_numbers, sort_by_length, group_by_first_letter
from math_utils import factorial, fibonacci, is_prime, greatest_common_divisor, least_common_multiple


def demo_calculator():
    """Demonstrate calculator operations."""
    print("\n=== Calculator Demo ===")
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 - 5 = {subtract(10, 5)}")
    print(f"10 * 5 = {multiply(10, 5)}")
    print(f"10 / 5 = {divide(10, 5)}")
    print(f"2 ^ 8 = {power(2, 8)}")


def demo_string_utils():
    """Demonstrate string utility functions."""
    print("\n=== String Utils Demo ===")
    text = "Hello World"
    print(f"Original text: '{text}'")
    print(f"Reversed: '{reverse_string(text)}'")
    print(f"Word count: {count_words(text)}")
    print(f"Capitalized: '{capitalize_words(text)}'")
    print(f"Is palindrome: {is_palindrome(text)}")
    print(f"Without vowels: '{remove_vowels(text)}'")
    
    palindrome_text = "racecar"
    print(f"\nIs '{palindrome_text}' a palindrome? {is_palindrome(palindrome_text)}")


def demo_data_processor():
    """Demonstrate data processing functions."""
    print("\n=== Data Processor Demo ===")
    
    numbers = [10, 5, 8, 15, 3, 7, 12]
    print(f"Numbers: {numbers}")
    print(f"Average: {find_average(numbers)}")
    print(f"Max/Min: {find_max_min(numbers)}")
    print(f"Even numbers: {filter_even_numbers(numbers)}")
    
    words = ["apple", "cat", "banana", "dog", "elephant", "ant", "bear"]
    print(f"\nWords: {words}")
    print(f"Sorted by length: {sort_by_length(words)}")
    print(f"Grouped by first letter: {group_by_first_letter(words)}")


def demo_math_utils():
    """Demonstrate advanced math utility functions."""
    print("\n=== Math Utils Demo ===")
    
    n = 5
    print(f"Factorial of {n}: {factorial(n)}")
    
    fib_count = 10
    print(f"First {fib_count} Fibonacci numbers: {fibonacci(fib_count)}")
    
    test_numbers = [17, 18, 19, 20]
    print(f"\nPrime number check:")
    for num in test_numbers:
        print(f"  {num} is prime: {is_prime(num)}")
    
    a, b = 48, 18
    print(f"\nGCD of {a} and {b}: {greatest_common_divisor(a, b)}")
    print(f"LCM of {a} and {b}: {least_common_multiple(a, b)}")


def main():
    """Main function to run all demonstrations."""
    print("=" * 50)
    print("Welcome to Python Project Demo!")
    print("=" * 50)
    
    demo_calculator()
    demo_string_utils()
    demo_data_processor()
    demo_math_utils()
    
    print("\n" + "=" * 50)
    print("Demo completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
