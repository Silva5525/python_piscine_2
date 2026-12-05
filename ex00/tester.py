import os
import tempfile

from load_csv import load


def main() -> None:
    """Run tests for exercise 00."""

    # Test 1: Valid CSV file
    print("\n--- 1. Valid CSV file ---")
    dataset = load("life_expectancy_years.csv")
    if dataset is not None:
        print(f"Dataset shape: {dataset.shape}")
        print(dataset)

    # Test 2: Missing file
    print("\n--- 2. Missing file ---")
    result = load("missing.csv")
    print(f"Result: {result}")

    # Test 3: Invalid file format
    print("\n--- 3. Invalid file format ---")
    invalid_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", suffix=".csv", delete=False
        ) as invalid_file:
            invalid_file.write(b"\xff\xff\xff")
            invalid_path = invalid_file.name

        result = load(invalid_path)
        print(f"Result: {result}")

    finally:
        if invalid_path is not None:
            os.unlink(invalid_path)

    # Test 4: Invalid path type
    print("\n--- 4. Invalid path type ---")
    result = load(42)
    print(f"Result: {result}")

    # Test 5: Empty path
    print("\n--- 5. Empty path ---")
    result = load("")
    print(f"Result: {result}")

    # Test 6: Directory instead of file
    print("\n--- 6. Directory instead of file ---")
    result = load(".")
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
