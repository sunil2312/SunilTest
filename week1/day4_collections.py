"""Day 4 - Lists, tuples, sets, dictionaries."""
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    words = [w.strip(".,!?;:\"'").lower() for w in text.split()]
    return dict(Counter(w for w in words if w))


def remove_duplicates(items: list) -> list:
    """Remove duplicates while keeping the original order."""
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def second_largest(nums: list[int]) -> int | None:
    unique = sorted(set(nums), reverse=True)
    return unique[1] if len(unique) >= 2 else None


def merge_dicts(a: dict, b: dict) -> dict:
    """Merge two dicts, summing values for shared keys."""
    merged = dict(a)
    for k, v in b.items():
        merged[k] = merged.get(k, 0) + v
    return merged


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None


if __name__ == "__main__":
    print(word_frequency("the cat and the hat"))
    print(two_sum([2, 7, 11, 15], 9))
