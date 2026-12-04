"""Compare the population of the campus country with another country.

The program loads ``population_total.csv`` and compares Germany's population
with Belgium's population from 1800 through 2050.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def parse_population_value(value: object) -> float:
    """Convert a population value with an optional magnitude suffix.

    Args:
        value: Population value read from the dataset.

    Returns:
        The population value as a number.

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


def plot_population(
    dataset: pd.DataFrame,
    first_country: str,
    second_country: str,
) -> None:
    """Display population data for two countries from 1800 through 2050.

    Args:
        dataset: Dataset containing country rows and year columns.
        first_country: First country to display.
        second_country: Second country to display.
    """
    if "country" not in dataset.columns:
        print("The dataset does not contain a country column.")
        return

    year_columns = [
        column
        for column in dataset.columns
        if str(column).isdigit() and 1800 <= int(column) <= 2050
    ]
    if not year_columns:
        print("The dataset does not contain the required years.")
        return

    countries = dataset[dataset["country"].isin(
        [first_country, second_country]
    )]
    if len(countries) != 2:
        print("The dataset does not contain both requested countries.")
        return

    try:
        years = [int(year) for year in year_columns]
        first_population = [
            parse_population_value(value)
            for value in countries.loc[
                countries["country"] == first_country, year_columns
            ].iloc[0]
        ]
        second_population = [
            parse_population_value(value)
            for value in countries.loc[
                countries["country"] == second_country, year_columns
            ].iloc[0]
        ]
    except (IndexError, TypeError, ValueError):
        print("The population data contains invalid values.")
        return

    plt.plot(years, first_population, label=first_country)
    plt.plot(years, second_population, label=second_country)
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.legend()
    plt.show()


def main() -> None:
    """Load the population dataset and display Germany versus Belgium."""
    data_path = Path(__file__).resolve().parent / "population_total.csv"
    dataset = load(str(data_path))
    if dataset is None:
        print(f"Unable to load {data_path.name}.")
        return

    plot_population(dataset, "Germany", "Belgium")


if __name__ == "__main__":
    main()

# USAGE:
#   python3 aff_pop.py
