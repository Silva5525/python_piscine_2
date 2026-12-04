# python_piscine_2

Training Piscine Python for Data Science - 2

## 📌 About

This repository contains practice code for working with datasets in Python using pandas and matplotlib.

The exercises focus on loading CSV datasets, extracting and comparing data, and visualizing information from the Gapminder datasets.

## 🗂️ Project Structure

```text
python_piscine_2/
├── ex00/
│   └── load_csv.py
├── ex01/
│   ├── load_csv.py
│   └── aff_life.py
├── ex02/
│   ├── load_csv.py
│   └── aff_pop.py
├── ex03/
│   ├── load_csv.py
│   └── projection_life.py
└── README.md
```

Each `exXX/` folder contains the files required for its exercise.

## ⚙️ Requirements

- Python **3.10**
- `pandas`
- `matplotlib`
- `flake8`

Check your Python version:

```bash
python3 --version
```

## 📦 Install Dependencies

Install the required Python packages on venv:

```bash
python3.10 -m venv .venv

source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install pandas matplotlib flake8

python --version
python -m pip list
```

## 🧪 Running and Checking the Exercises

Check the code style with flake8:

```bash
flake8 .
```

The following CSV datasets are used as test data for the exercises:

- `life_expectancy_years.csv`
- `population_total.csv`
- `income_per_person_gdppercapita_ppp_inflation_adjusted.csv`

Make sure the required CSV files are available in the corresponding exercise directories before running the programs.

Run the exercises from the project root:

```bash
python3 ex00/load_csv.py ex00/life_expectancy_years.csv
python3 ex01/aff_life.py
python3 ex02/aff_pop.py
python3 ex03/projection_life.py
```

## 📊 Exercises

### ex00 — Load CSV

```bash
python3 ex00/load_csv.py ex00/life_expectancy_years.csv
```

Loads a CSV dataset using pandas and displays its dimensions.

Example output:

```text
Loading dataset of dimensions (195, 302)
```

### ex01 — Life Expectancy


```bash
python3 ex01/aff_life.py
```

Loads the life expectancy dataset and displays the life expectancy of the campus country over time.

The exercise uses:

- `life_expectancy_years.csv`
- Germany

### ex02 — Population

```bash
python3 ex02/aff_pop.py
```

Loads the population dataset and compares the population of the campus country with another country.

The exercise uses:

- `population_total.csv`
- Germany
- Belgium
- Years 1800–2050

### ex03 — Life Expectancy Projection

```bash
python3 ex03/projection_life.py
```

Loads income and life expectancy datasets and displays the relationship between gross national product per person and life expectancy for the year 1900.

The exercise uses:

- `income_per_person_gdppercapita_ppp_inflation_adjusted.csv`
- `life_expectancy_years.csv`

## 📁 Datasets

The exercises use the following Gapminder datasets:

| Dataset | Description |
|---|---|
| `life_expectancy_years.csv` | Life expectancy data for different countries over time |
| `population_total.csv` | Population data for different countries over time |
| `income_per_person_gdppercapita_ppp_inflation_adjusted.csv` | Income per person data adjusted for inflation and purchasing power parity |

The datasets are used for local execution and testing. They do not need to be permanently stored in the repository unless specified by the exercise.

## ▶️ Running an Exercise

Run an exercise from its directory after placing the required dataset files there:

```bash
cd ex01
python3 aff_life.py
```

For exercises that require CSV datasets, make sure the corresponding files are available in the exercise directory before running the program.