"""Day 3 - Functions and string manipulation."""


def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(s: str) -> int:
    return sum(1 for ch in s.lower() if ch in "aeiou")


def reverse_words(sentence: str) -> str:
    return " ".join(reversed(sentence.split()))


def capitalize_words(sentence: str) -> str:
    return " ".join(w[:1].upper() + w[1:].lower() for w in sentence.split())


def factorial(n: int) -> int:
    """Recursive factorial."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return 1 if n <= 1 else n * factorial(n - 1)


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))
    print(reverse_words("hello world from python"))
