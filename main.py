# Advanced Numeric Pattern Generator
# Generates a hollow numeric diamond or a symmetric numeric diamond based on
# user-specified dimensions, validates inputs, and aligns multi-digit numbers cleanly.


def validate_dimension(n, pattern_type):
    """Validates dimension n based on the chosen pattern type."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise ValueError("Dimension must be an integer.")
    if pattern_type == "HOLLOW" and n < 2:
        raise ValueError("Hollow numeric diamond requires dimension n >= 2.")
    if pattern_type == "SYMMETRIC" and n < 1:
        raise ValueError("Symmetric numeric diamond requires dimension n >= 1.")


def build_hollow_diamond(n):
    """
    Builds a hollow diamond of half-height n (total rows = 2*n - 1).
    Outer boundary numbers use the row/level index (1..n).
    """
    validate_dimension(n, "HOLLOW")
    cell_width = len(str(n))
    lines = []

    # Build row indices: 1, 2, ..., n, ..., 2, 1
    levels = list(range(1, n + 1)) + list(range(n - 1, 0, -1))

    for level in levels:
        leading_spaces = " " * ((n - level) * (cell_width + 1))
        num_str = f"{level:>{cell_width}}"

        if level == 1:
            row = leading_spaces + num_str
        else:
            inner_gap_slots = 2 * level - 3
            inner_spaces = " " * (inner_gap_slots * (cell_width + 1))
            row = leading_spaces + num_str + " " + inner_spaces + num_str

        lines.append(row.rstrip())

    return "\n".join(lines)


def build_symmetric_diamond(n):
    """
    Builds a symmetric numeric diamond of half-height n (total rows = 2*n - 1).
    Each row ascends from 1 up to `level` and descends back to 1.
    """
    validate_dimension(n, "SYMMETRIC")
    cell_width = len(str(n))
    lines = []

    levels = list(range(1, n + 1)) + list(range(n - 1, 0, -1))

    for level in levels:
        leading_spaces = " " * ((n - level) * (cell_width + 1))
        ascending = [f"{i:>{cell_width}}" for i in range(1, level + 1)]
        descending = [f"{i:>{cell_width}}" for i in range(level - 1, 0, -1)]
        row_tokens = ascending + descending
        row = leading_spaces + " ".join(row_tokens)
        lines.append(row.rstrip())

    return "\n".join(lines)


def generate_pattern(pattern_type, n):
    """Dispatches pattern generation after normalizing pattern_type."""
    normalized = pattern_type.strip().upper()
    if normalized in ("1", "HOLLOW", "HOLLOW_DIAMOND"):
        return build_hollow_diamond(n)
    if normalized in ("2", "SYMMETRIC", "SYMMETRIC_DIAMOND"):
        return build_symmetric_diamond(n)
    raise ValueError("Invalid pattern choice. Choose 'hollow' or 'symmetric'.")


def main():
    print("Advanced Numeric Pattern Generator")
    print("1. Hollow Numeric Diamond (n >= 2)")
    print("2. Symmetric Numeric Diamond (n >= 1)")

    choice = input("Select pattern type (1/hollow or 2/symmetric): ").strip()
    raw_n = input("Enter dimension n: ").strip()

    try:
        if not raw_n.lstrip("-").isdigit():
            raise ValueError("Please enter a valid whole number for dimension n.")
        n = int(raw_n)
        pattern_output = generate_pattern(choice, n)
        print("\nGenerated Pattern:\n")
        print(pattern_output)
    except ValueError as err:
        print(f"\nValidation Error: {err}")


if __name__ == "__main__":
    main()
