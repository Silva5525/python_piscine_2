"""Display life expectancy in relation to income for the year 1900.

The program loads the income and life expectancy datasets, matches countries,
and displays one point for each country using the values from 1900.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def parse_income_value(value: object) -> float:
    """Convert an income value with an optional magnitude suffix.

    Args:
        value: Income value read from the dataset.

    Returns:
        The income value as a number.

    Raises:
        ValueError: If the value cannot be converted to a number.
    """
    if isinstance(value, (int, float)):
        return float(value)

    text = str(value).strip()
    multiplier = 1
    if text.endswith(("k", "K")):
        multiplier = 1_000
        text = text[:-1]
    elif text.endswith(("M", "m")):
        multiplier = 1_000_000
        text = text[:-1]
    elif text.endswith(("B", "b")):
        multiplier = 1_000_000_000
        text = text[:-1]

    return float(text) * multiplier


def plot_projection(
    income_dataset: pd.DataFrame,
    life_dataset: pd.DataFrame,
) -> None:
    """Display the income and life expectancy relationship for 1900.

    Args:
        income_dataset: Dataset containing country income values.
        life_dataset: Dataset containing country life expectancy values.
    """
    if "country" not in income_dataset.columns:
        print("The income dataset does not contain a country column.")
        return
    if "country" not in life_dataset.columns:
        print("The life expectancy dataset does not contain a country column.")
        return
    if "1900" not in income_dataset.columns:
        print("The income dataset does not contain the year 1900.")
        return
    if "1900" not in life_dataset.columns:
        print("The life expectancy dataset does not contain the year 1900.")
        return

    income_values = income_dataset[["country", "1900"]].rename(
        columns={"1900": "income"}
    )
    life_values = life_dataset[["country", "1900"]].rename(
        columns={"1900": "life_expectancy"}
    )
    matched_values = income_values.merge(life_values, on="country")

    try:
        income = [
            parse_income_value(value)
            for value in matched_values["income"]
        ]
        life_expectancy = [
            float(value)
            for value in matched_values["life_expectancy"]
        ]
    except (TypeError, ValueError):
        print("The datasets contain invalid values for the year 1900.")
        return

    plt.scatter(
        income,
        life_expectancy,
        label="Countries (1900)",
    )
    plt.title("Life Expectancy and Gross National Product in 1900")
    plt.xlabel("Gross national product per person")
    plt.ylabel("Life expectancy")
    plt.legend()
    plt.show()


def main() -> None:
    """Load both datasets and display their 1900 relationship."""
    data_directory = Path(__file__).resolve().parent
    income_path = (
        data_directory
        / "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )
    life_path = data_directory / "life_expectancy_years.csv"

    income_dataset = load(str(income_path))
    life_dataset = load(str(life_path))
    if income_dataset is None or life_dataset is None:
        print("Unable to load the required datasets.")
        return

    plot_projection(income_dataset, life_dataset)


if __name__ == "__main__":
    main()

# USAGE:
#   python3 projection_life.py
