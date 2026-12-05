
"""
aff_pop.py — Compare the population of two countries over time.

Behavior:
    The program:
        1) loads the population dataset from a CSV file
        2) checks if the dataset was loaded successfully
        3) checks if the dataset contains a country column
        4) extracts the available years from 1800 through 2050
        5) searches for both requested countries
        6) converts population values into numbers
        7) displays both countries' populations in a line plot

    The function parse_population_value:
        1) checks if the value is already a number
        2) converts the value into a string
        3) checks for an optional magnitude suffix (k, M or B)
        4) applies the corresponding multiplier
        5) returns the population as a number

    If the dataset cannot be loaded or contains invalid data,
    it prints a clear error message and returns.
"""

# Path is used to locate the CSV file relative to this Python script.
from pathlib import Path

# matplotlib is used to create and display the line plot.
import matplotlib.pyplot as plt

# pandas is used to load and process the CSV dataset.
import pandas as pd

# Import the load function to read the CSV file.
from load_csv import load


def parse_population_value(value: object) -> float:
    """Convert a population value with an optional magnitude suffix.

    Parameters:
        value:
            The population value read from the dataset.

    Returns:
        The population value as a number.

    Raises:
        ValueError:
            If the value cannot be converted into a number.
    """
    # If the value is already an integer or float, convert it to float.
    if isinstance(value, (int, float)):
        return float(value)

    # Convert the value to a string and remove surrounding whitespace.
    text = str(value).strip()

    # Set the default multiplier to 1.
    multiplier = 1

    # Check if the value ends with k or K (thousands).
    if text.endswith(("k", "K")):
        multiplier = 1_000
        text = text[:-1]

    # Check if the value ends with M or m (millions).
    elif text.endswith(("M", "m")):
        multiplier = 1_000_000
        text = text[:-1]

    # Check if the value ends with B or b (billions).
    elif text.endswith(("B", "b")):
        multiplier = 1_000_000_000
        text = text[:-1]

    # Convert the remaining string to a float and apply the multiplier.
    return float(text) * multiplier


def plot_population(
    dataset: pd.DataFrame,
    first_country: str,
    second_country: str,
) -> None:
    """Display population data for two countries from 1800 through 2050.

    Parameters:
        dataset:
            The dataset containing country rows and year columns.
        first_country:
            The first country whose population should be displayed.
        second_country:
            The second country whose population should be displayed.

    Returns:
        None. Displays a line plot comparing both countries.
    """
    # Check that the dataset contains a country column.
    if "country" not in dataset.columns:
        print("The dataset does not contain a country column.")
        return

    # Extract only the year columns between 1800 and 2050.
    # Check that each column name contains a valid year.
    year_columns = [
        column
        for column in dataset.columns
        if str(column).isdigit() and 1800 <= int(column) <= 2050
    ]

    # Check if the dataset contains any of the required years.
    if not year_columns:
        print("The dataset does not contain the required years.")
        return

    # Filter the dataset to keep only the two requested countries.
    countries = dataset[dataset["country"].isin(
        [first_country, second_country]
    )]

    # Check that both requested countries were found.
    if len(countries) != 2:
        print("The dataset does not contain both requested countries.")
        return

    try:
        # Convert the year column names from strings to integers.
        years = [int(year) for year in year_columns]

        # Extract the first country's population values.
        # Convert each value into a number using parse_population_value.
        first_population = [
            parse_population_value(value)
            for value in countries.loc[
                countries["country"] == first_country, year_columns
            ].iloc[0]
        ]

        # Extract and convert the second country's population values.
        second_population = [
            parse_population_value(value)
            for value in countries.loc[
                countries["country"] == second_country, year_columns
            ].iloc[0]
        ]

    # Handle missing rows, invalid data types or values that aren't converted.
    except (IndexError, TypeError, ValueError):
        print("The population data contains invalid values.")
        return

    # Create a line plot for the first country.
    plt.plot(years, first_population, label=first_country)

    # Create a line plot for the second country.
    plt.plot(years, second_population, label=second_country)

    # Set the title and labels of the plot.
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")

    # Display the legend to identify both countries.
    plt.legend()

    # Display the plot.
    plt.show()


def main() -> None:
    """Load the population dataset and display Germany versus Belgium."""
    # Get the directory containing the current Python script.
    # Build the path to the population CSV file.
    data_path = Path(__file__).resolve().parent / "population_total.csv"

    # Load the CSV dataset using the load function.
    dataset = load(str(data_path))

    # Check if the dataset was loaded successfully.
    if dataset is None:
        print(f"Unable to load {data_path.name}.")
        return

    # Compare the population of Germany and Belgium.
    plot_population(dataset, "Germany", "Belgium")


# Execute main only when this file is run directly.
if __name__ == "__main__":
    main()


# USAGE:
#   python3 aff_pop.py
