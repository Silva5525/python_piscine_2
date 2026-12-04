"""Load a CSV dataset and report its dimensions.

The module exposes a ``load`` function for reading CSV files with pandas.
When the file cannot be read or does not contain a valid dataset, ``load``
returns ``None`` instead of allowing the exception to escape.
"""

import sys
from typing import Optional

import pandas as pd


def load(path: str) -> Optional[pd.DataFrame]:
    """Load a CSV dataset, print its dimensions, and return it.

    Args:
        path: Path to the CSV file to load.

    Returns:
        The loaded pandas DataFrame, or ``None`` when loading fails.
    """
    if not isinstance(path, str) or not path:
        return None

    try:
        dataset = pd.read_csv(path)
    except (OSError, ValueError):
        return None

    print(f"Loading dataset of dimensions {dataset.shape}")
    return dataset


def main() -> None:
    """Run a small command-line test for the dataset loader."""
    if len(sys.argv) != 2:
        print("Usage: python3 load_csv.py <path>")
        return

    load(sys.argv[1])


if __name__ == "__main__":
    main()

# USAGE:
#   python3 load_csv.py life_expectancy_years.csv
