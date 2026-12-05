import pandas as pd

from load_csv import load
from aff_pop import parse_population_value, plot_population


def main() -> None:
    """Run tests for exercise 02."""

    # Test 1: Valid population comparison
    print("\n--- 1. Valid population comparison ---")
    dataset = load("population_total.csv")
    if dataset is not None:
        plot_population(dataset, "Germany", "Belgium")

    # Test 2: Population value conversion
    print("\n--- 2. Population value conversion ---")
    print(f"150k = {parse_population_value('150k')}")
    print(f"2.5M = {parse_population_value('2.5M')}")
    print(f"1.2B = {parse_population_value('1.2B')}")
    print(f"500 = {parse_population_value(500)}")

    # Test 3: Missing CSV file
    print("\n--- 3. Missing CSV file ---")
    dataset = load("missing.csv")
    if dataset is None:
        print("Dataset loading failed as expected.")

    # Test 4: Missing country column
    print("\n--- 4. Missing country column ---")
    invalid_dataset = pd.DataFrame({
        "1800": [1000],
        "1801": [1100]
    })
    plot_population(invalid_dataset, "Germany", "Belgium")

    # Test 5: Missing year columns
    print("\n--- 5. Missing year columns ---")
    invalid_dataset = pd.DataFrame({
        "country": ["Germany", "Belgium"],
        "name": ["Germany", "Belgium"]
    })
    plot_population(invalid_dataset, "Germany", "Belgium")

    # Test 6: Missing requested country
    print("\n--- 6. Missing requested country ---")
    invalid_dataset = pd.DataFrame({
        "country": ["Germany"],
        "1800": [1000],
        "1801": [1100]
    })
    plot_population(invalid_dataset, "Germany", "Belgium")

    # Test 7: Invalid population values
    print("\n--- 7. Invalid population values ---")
    invalid_dataset = pd.DataFrame({
        "country": ["Germany", "Belgium"],
        "1800": ["invalid", "invalid"]
    })
    plot_population(invalid_dataset, "Germany", "Belgium")

    # Test 8: Invalid population conversion
    print("\n--- 8. Invalid population conversion ---")
    try:
        parse_population_value("not a number")
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
