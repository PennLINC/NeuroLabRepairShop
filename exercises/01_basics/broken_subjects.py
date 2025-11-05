"""
Exercise 01 (🔧 Beginner)

Goal: Practice basic Python (types, loops, list/set, simple logic) by repairing
subject ID parsing utilities. These functions are intentionally broken in realistic ways.

# LEARNING GOAL: String manipulation, type conversion, defensive programming
"""

from typing import Iterable, List, Set


def parse_subject_ids(raw_ids: Iterable[str]) -> List[str]:
    """Return a sorted list of subject IDs like 'sub-001'.

    Hints:
    - IDs should be lowercased and zero-padded to 3 digits
    - Ignore values that do not start with 'sub-'
    - Remove duplicates but return a list (sorted)
    """

    # BUGS:
    # - Mixed types: sometimes integers appear; casting breaks
    # - Wrong padding and slicing
    # - Duplicates handling returns a set (unordered)
    # - Returns unsorted order

    cleaned: Set[str] = set()
    for sid in raw_ids:
        s = str(sid).strip()  # ensure string and trim whitespace
        s = s.lower()
        if not s.startswith("sub-"):
            continue
        # Extract numeric part; BUG: incorrect split logic and padding
        num = s.replace("sub-", "")
        try:
            val = int(num)
        except ValueError:
            # Skip malformed numeric parts
            continue
        padded = f"{val:03d}"
        cleaned.add(f"sub-{padded}")

    # Convert to sorted list for deterministic ordering
    subject_ids = sorted(cleaned)
    return subject_ids


def count_minors(subject_id_to_age: dict) -> int:
    """Count subjects with age < 18.

    Accepts a mapping { 'sub-001': 12.3, ... }.
    """

    # BUGS:
    # - Off-by-one thresholds
    # - None/NaN handling
    # - Key type mismatches

    count = 0
    for _, age in subject_id_to_age.items():
        if age is None:
            # Skip missing ages
            continue
        try:
            age_val = float(age)
        except (TypeError, ValueError):
            continue
        if age_val < 18.0:
            count += 1
    return count


# TODO: This loop is slow - can you vectorize it?
def is_valid_subject_id(subject_id: str) -> bool:
    """Validate an ID of the form 'sub-XYZ' with XYZ numeric and zero-padded to 3.

    # HINT: Use str methods and length checks; keep logic clear and readable.
    """
    if not isinstance(subject_id, str):
        return False
    if not subject_id.startswith("sub-"):
        return False
    num = subject_id[4:]
    return len(num) == 3 and num.isdigit()


