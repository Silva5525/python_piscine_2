"""Display the life expectancy of the campus country.

The program loads ``life_expectancy_years.csv`` and displays the life
expectancy of Germany over time.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def plot_life_expectancy(
    dataset: pd.DataFrame,
    country: str,
) -> None:
    """Display one country's life expectancy over the available years.

    Args:
        dataset: Dataset containing country rows and year columns.
        country: Country whose life expectancy should be displayed.
    """
    if "country" not in dataset.columns:
        print("The dataset does not contain a country column.")
        return

    country_data = dataset[dataset["country"] == country]
    if country_data.empty:
        print(f"Country not found: {country}")
        return

    years = dataset.columns[1:].astype(int)
    life_expectancy = country_data.iloc[0, 1:]

    plt.plot(years, life_expectancy, label=country)
    plt.xticks(range(1800, 2101, 20), rotation=45)
    plt.title(f"{country} Life Expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.legend()
    plt.show()


def main() -> None:
    """Load the life expectancy dataset and display
    the campus country's data.
    """
    data_path = Path(__file__).resolve().parent / "life_expectancy_years.csv"
    dataset = load(str(data_path))
    if dataset is None:
        print(f"Unable to load {data_path.name}.")
        return

    plot_life_expectancy(dataset, "Germany")


if __name__ == "__main__":
    main()

# USAGE:
#   python3 aff_life.py
