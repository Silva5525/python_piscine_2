
"""
aff_life.py — Display the life expectancy of Germany over time.

Behavior:
    The program:
        1) loads the life expectancy dataset from a CSV file
        2) checks if the dataset was loaded successfully
        3) checks if the dataset contains a country column
        4) searches for the requested country
        5) extracts the available years and life expectancy values
        6) displays the life expectancy over time in a line plot

    If the dataset cannot be loaded or the country is not found,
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


def plot_life_expectancy(
    dataset: pd.DataFrame,
    country: str,
) -> None:
    """Display one country's life expectancy over the available years.

    Parameters:
        dataset:
            The dataset containing country rows and year columns.
        country:
            The country whose life expectancy should be displayed.

    Returns:
        None. Displays a line plot of the country's life expectancy.
    """
    # Check that the dataset contains a country column.
    if "country" not in dataset.columns:
        print("The dataset does not contain a country column.")
        return

    # Filter the dataset to get only the requested country.
    country_data = dataset[dataset["country"] == country]

    # Check if the requested country exists in the dataset.
    if country_data.empty:
        print(f"Country not found: {country}")
        return

    # Extract the year columns and convert them from strings to integers.
    years = dataset.columns[1:].astype(int)

    # Extract the life expectancy values for the requested country.
    life_expectancy = country_data.iloc[0, 1:]

    # Create a line plot using the years and life expectancy values.
    plt.plot(years, life_expectancy, label=country)

    # Set the x-axis ticks to display every 20 years.
    plt.xticks(range(1800, 2101, 20), rotation=45)

    # Set the title and labels of the plot.
    plt.title(f"{country} Life Expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")

    # Display the legend to identify the plotted country.
    plt.legend()

    # Display the plot.
    plt.show()


def main() -> None:
    """Load the life expectancy dataset and display Germany's data."""
    # Get the directory containing the current Python script.
    # Build the path to the life expectancy CSV file.
    data_path = Path(__file__).resolve().parent / "life_expectancy_years.csv"

    # Load the CSV dataset using the load function.
    dataset = load(str(data_path))

    # Check if the dataset was loaded successfully.
    if dataset is None:
        print(f"Unable to load {data_path.name}.")
        return

    # Display the life expectancy of Germany.
    plot_life_expectancy(dataset, "Germany")


# Execute main only when this file is run directly.
if __name__ == "__main__":
    main()


# USAGE:
#   python3 aff_life.py
