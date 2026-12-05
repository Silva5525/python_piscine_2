
"""
load_csv.py — Load a CSV dataset and report its dimensions.

Behavior:
    The function load:
        1) checks that the path is a non-empty string
        2) reads the CSV file using pandas
        3) catches errors if the file cannot be read
        4) prints the dimensions of the dataset
        5) returns the loaded DataFrame

    If an error happens, it returns None.
"""

# sys is used to access command-line arguments.
import sys

# Optional is used to indicate that the function can return None.
from typing import Optional

# pandas is used to read CSV files and handle tabular data.
import pandas as pd


def load(path: str) -> Optional[pd.DataFrame]:
    """Load a CSV dataset, print its dimensions, and return it.

    Parameters:
        path:
            The path to the CSV file.

    Returns:
        A pandas DataFrame if the file is loaded successfully.
        None if an error occurs.
    """
    # Check that the given path is a non-empty string.
    if not isinstance(path, str) or not path:
        return None

    try:
        # Read the CSV file into a pandas DataFrame.
        dataset = pd.read_csv(path)

    # Error if the file cannot be opened or the CSV cannot be parsed.
    except (OSError, ValueError):
        return None

    # Print the dimensions (rows, columns) of the dataset.
    print(f"Loading dataset of dimensions {dataset.shape}")

    return dataset


def main() -> None:
    """Run a small command-line test for the dataset loader."""
    # Check that exactly one argument (the CSV file path) is provided.
    if len(sys.argv) != 2:
        print("Usage: python3 load_csv.py <path>")
        return

    # Load the dataset using the path provided as an argument.
    load(sys.argv[1])


if __name__ == "__main__":
    main()


# USAGE:
#   python3 load_csv.py life_expectancy_years.csv
