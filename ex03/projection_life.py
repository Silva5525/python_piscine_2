
"""
projection_life.py — Display life expectancy in relation to income for 1900.

Behavior:
    The program:
        1) loads the income and life expectancy datasets from CSV files
        2) checks if both datasets were loaded successfully
        3) checks if both datasets contain a country column
        4) checks if both datasets contain the year 1900
        5) extracts the income and life expectancy values for 1900
        6) matches countries from both datasets
        7) converts the values into numbers
        8) displays one point for each country in a scatter plot

    The function parse_income_value:
        1) checks if the value is already a number
        2) converts the value into a string
        3) checks for an optional magnitude suffix (k, M or B)
        4) applies the corresponding multiplier
        5) returns the income as a number

    If the datasets cannot be loaded or contain invalid data,
    it prints a clear error message and returns.
"""

# Path is used to locate the CSV files relative to this Python script.
from pathlib import Path

# matplotlib is used to create and display the scatter plot.
import matplotlib.pyplot as plt

# pandas is used to load, filter and combine the CSV datasets.
import pandas as pd

# Import the load function to read the CSV files.
from load_csv import load


def parse_income_value(value: object) -> float:
    """Convert an income value with an optional magnitude suffix.

    Parameters:
        value:
            The income value read from the dataset.

    Returns:
        The income value as a number.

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


def plot_projection(
    income_dataset: pd.DataFrame,
    life_dataset: pd.DataFrame,
) -> None:
    """Display the income and life expectancy relationship for 1900.

    Parameters:
        income_dataset:
            The dataset containing country income values.
        life_dataset:
            The dataset containing country life expectancy values.

    Returns:
        None. Displays a scatter plot comparing income and life expectancy.
    """
    # Check that the income dataset contains a country column.
    if "country" not in income_dataset.columns:
        print("The income dataset does not contain a country column.")
        return

    # Check that the life expectancy dataset contains a country column.
    if "country" not in life_dataset.columns:
        print("The life expectancy dataset does not contain a country column.")
        return

    # Check that the income dataset contains the year 1900.
    if "1900" not in income_dataset.columns:
        print("The income dataset does not contain the year 1900.")
        return

    # Check that the life expectancy dataset contains the year 1900.
    if "1900" not in life_dataset.columns:
        print("The life expectancy dataset does not contain the year 1900.")
        return

    # Extract the country names and income values for 1900.
    # Rename the year column to make its purpose clearer.
    income_values = income_dataset[["country", "1900"]].rename(
        columns={"1900": "income"}
    )

    # Extract the country names and life expectancy values for 1900.
    # Rename the year column to make its purpose clearer.
    life_values = life_dataset[["country", "1900"]].rename(
        columns={"1900": "life_expectancy"}
    )

    # Merge both datasets using the country column.
    # Only countries present in both datasets are included.
    matched_values = income_values.merge(life_values, on="country")

    try:
        # Extract the income values and convert them into numbers.
        income = [
            parse_income_value(value)
            for value in matched_values["income"]
        ]

        # Extract the life expectancy values and convert them into floats.
        life_expectancy = [
            float(value)
            for value in matched_values["life_expectancy"]
        ]

    # Handle values that cannot be converted into numbers.
    except (TypeError, ValueError):
        print("The datasets contain invalid values for the year 1900.")
        return

    # Create a scatter plot with one point for each matched country.
    # Income is displayed on the x-axis and life expectancy on the y-axis.
    plt.scatter(
        income,
        life_expectancy,
        label="Countries (1900)",
    )

    # Set the title and labels of the plot.
    plt.title("Life Expectancy and Gross National Product in 1900")
    plt.xlabel("Gross national product per person")
    plt.ylabel("Life expectancy")

    # Display the legend.
    plt.legend()

    # Display the plot.
    plt.show()


def main() -> None:
    """Load both datasets and display their 1900 relationship."""
    # Get the directory containing the current Python script.
    data_directory = Path(__file__).resolve().parent

    # Build the path to the income dataset.
    income_path = (
        data_directory
        / "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )

    # Build the path to the life expectancy dataset.
    life_path = data_directory / "life_expectancy_years.csv"

    # Load both CSV datasets using the load function.
    income_dataset = load(str(income_path))
    life_dataset = load(str(life_path))

    # Check if both datasets were loaded successfully.
    if income_dataset is None or life_dataset is None:
        print("Unable to load the required datasets.")
        return

    # Display the relationship between income and life expectancy.
    plot_projection(income_dataset, life_dataset)


# Execute main only when this file is run directly.
if __name__ == "__main__":
    main()


# USAGE:
#   python3 projection_life.py
