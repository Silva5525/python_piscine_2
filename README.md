# python_piscine_2

Training Piscine Python for datascience - 2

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

* Python **3.10+**
* `pandas`
* `matplotlib`
* `flake8`

Check your Python version:

```bash
python3 --version
```

## 📦 Install Dependencies

Install the required Python packages:

```bash
pip install pandas matplotlib flake8
```

## 🧪 Test and Style Check

Run an exercise from the project root:

```bash
python3 ex00/load_csv.py
python3 ex01/aff_life.py
python3 ex02/aff_pop.py
python3 ex03/projection_life.py
```

Check the code style:

```bash
flake8 .
```

## 📊 Exercises

### ex00 — Load CSV

Loads a CSV dataset using pandas and displays its dimensions.

Example:

```text
Loading dataset of dimensions (195, 302)
```

### ex01 — Life Expectancy

Loads the life expectancy dataset and displays the life expectancy of the campus country over time.

### ex02 — Population

Loads the population dataset and compares the population of the campus country with another country.

The exercise uses:

- Germany
- Belgium

and displays the population from 1800 to 2050.

### ex03 — Life Expectancy Projection

Loads income and life expectancy datasets and displays the relationship between gross national product per person and life expectancy for the year 1900.

## 📁 Datasets

The exercises use Gapminder datasets supplied with the Piscine:

- `life_expectancy_years.csv`
- `population_total.csv`
- `income_per_person_gdppercapita_ppp_inflation_adjusted.csv`

The datasets are used for local execution and are not required to be permanently stored in the repository unless specified by the exercise.

## ▶️ Running an Exercise

Run an exercise from its directory after placing the required dataset files there:

```bash
cd ex01
python3 aff_life.py
```

For exercises that require CSV datasets, make sure the corresponding dataset files are available in the exercise directory before running the program.
```
