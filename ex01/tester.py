import pandas as pd

from load_csv import load
from aff_life import plot_life_expectancy


def main() -> None:
    """Run tests for exercise 01."""

    # Test 1: Valid life expectancy plot for Germany
    print("\n--- 1. Valid life expectancy plot ---")
    dataset = load("life_expectancy_years.csv")

    if dataset is not None:
        plot_life_expectancy(dataset, "Germany")

    # Test 2: Country does not exist
    print("\n--- 2. Country not found ---")
    if dataset is not None:
        plot_life_expectancy(dataset, "Atlantis")

    # Test 3: Missing country column
    print("\n--- 3. Missing country column ---")
    invalid_dataset = pd.DataFrame({
        "1800": [30.0],
        "1801": [30.5],
    })
    plot_life_expectancy(invalid_dataset, "Germany")

    # Test 4: Empty dataset
    print("\n--- 4. Empty dataset ---")
    empty_dataset = pd.DataFrame()
    plot_life_expectancy(empty_dataset, "Germany")

    # Test 5: Different country
    print("\n--- 5. Valid plot for another country ---")
    if dataset is not None:
        plot_life_expectancy(dataset, "France")


if __name__ == "__main__":
    main()
