import pandas as pd

from load_csv import load
from projection_life import parse_income_value, plot_projection


def main() -> None:
    """Run tests for exercise 03."""

    # Test 1: Valid income and life expectancy comparison
    print("\n--- 1. Valid projection for 1900 ---")
    income_dataset = load(
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )
    life_dataset = load("life_expectancy_years.csv")

    if income_dataset is not None and life_dataset is not None:
        plot_projection(income_dataset, life_dataset)

    # Test 2: Income value conversion
    print("\n--- 2. Income value conversion ---")
    print(f"150k = {parse_income_value('150k')}")
    print(f"2.5M = {parse_income_value('2.5M')}")
    print(f"1.2B = {parse_income_value('1.2B')}")
    print(f"500 = {parse_income_value(500)}")

    # Test 3: Missing income dataset
    print("\n--- 3. Missing income dataset ---")
    income_dataset = load("missing.csv")
    life_dataset = load("life_expectancy_years.csv")

    if income_dataset is None:
        print("Income dataset loading failed as expected.")

    # Test 4: Missing country column in income dataset
    print("\n--- 4. Missing country column in income dataset ---")
    invalid_income = pd.DataFrame({
        "1900": [1000],
    })
    valid_life = pd.DataFrame({
        "country": ["Germany"],
        "1900": [45.0],
    })
    plot_projection(invalid_income, valid_life)

    # Test 5: Missing country column in life expectancy dataset
    print("\n--- 5. Missing country column in life dataset ---")
    valid_income = pd.DataFrame({
        "country": ["Germany"],
        "1900": [1000],
    })
    invalid_life = pd.DataFrame({
        "1900": [45.0],
    })
    plot_projection(valid_income, invalid_life)

    # Test 6: Missing year 1900 in income dataset
    print("\n--- 6. Missing year 1900 in income dataset ---")
    invalid_income = pd.DataFrame({
        "country": ["Germany"],
        "1901": [1100],
    })
    plot_projection(invalid_income, valid_life)

    # Test 7: Missing year 1900 in life expectancy dataset
    print("\n--- 7. Missing year 1900 in life dataset ---")
    invalid_life = pd.DataFrame({
        "country": ["Germany"],
        "1901": [46.0],
    })
    plot_projection(valid_income, invalid_life)

    # Test 8: Invalid income values
    print("\n--- 8. Invalid income values ---")
    invalid_income = pd.DataFrame({
        "country": ["Germany"],
        "1900": ["invalid"],
    })
    valid_life = pd.DataFrame({
        "country": ["Germany"],
        "1900": [45.0],
    })
    plot_projection(invalid_income, valid_life)

    # Test 9: Invalid life expectancy values
    print("\n--- 9. Invalid life expectancy values ---")
    valid_income = pd.DataFrame({
        "country": ["Germany"],
        "1900": [1000],
    })
    invalid_life = pd.DataFrame({
        "country": ["Germany"],
        "1900": ["invalid"],
    })
    plot_projection(valid_income, invalid_life)

    # Test 10: Invalid income conversion
    print("\n--- 10. Invalid income conversion ---")
    try:
        parse_income_value("not a number")
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
