# Salary exploration

[![CI](https://github.com/simonerigoni/salary_exploration/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/simonerigoni/salary_exploration/actions/workflows/ci.yml?query=branch%3Amaster) [![License](https://img.shields.io/github/license/simonerigoni/salary_exploration)](LICENSE.md) [![Python](https://img.shields.io/badge/python-3.15-blue)](pyproject.toml) [![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv) [![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit) [![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen?logo=renovatebot)](https://renovatebot.com)

## Introduction

The idea is to automatically search on [payscale.com](https://www.payscale.com/) the salary for a list of jobs in different countries and visualize the results with a Dash web application.

## Software and Libraries

This project uses Python 3.15 and the most important packages are:

- [Pandas](https://pandas.pydata.org): read and write the CSV files
- [Selenium](https://pypi.org/project/selenium/): drive Firefox to scrape the salaries
- [Dash](https://dash.plotly.com/) and [Plotly](https://plotly.com/python/): the web application

## Data

Have a look at the `data` folder and its [DATA.md](data/DATA.md) file.

## Local configuration

To set up a local environment and install all dependencies, run `uv sync` from the project folder.

The notebooks need a few extra libraries. Install them with:

```bash
uv sync --group notebook
```

Then run the checks with:

```bash
uv run pre-commit run --all-files
uv run pytest
```

## Code Quality

Code quality is maintained through automated checks and linting using pre-commit.

Pre-commit is a framework for managing and maintaining multi-language pre-commit hooks. A pre-commit hook is a script that runs before a commit operation in a version control system. This allows to shift left code quality checks and remediations. You can change the hooks by updating the file `.pre-commit-config.yaml`.

To trigger the pre-commit hooks without an actual commit you can run `uv run pre-commit run --all-files -v`.

It is also possible to run manually the individual tools:

- `uv run ruff check --fix`
- `uv run ruff format .`
- `uv run pyright .`

## Testing

Tests are implemented using `pytest` and coverage is tracked with `pytest-cov`. See [tests/TESTS.md](tests/TESTS.md) for how to run them and what each test file covers; the coverage report is in [tests/COVERAGE.md](tests/COVERAGE.md).

## Running the code

<pre>
|-- salary_exploration: project folder
    |-- dash_app.py: web application to visualize the data
    |-- src/salary_exploration: the package
    |   |-- config.py: folders, filenames and default search
    |   |-- exploration.py: runs an exploration (the salary-exploration command)
    |   |-- extract.py: scrapes the salaries from payscale.com
    |   |-- transform.py: converts the salaries to Euro
    |   |-- browser.py: opens Firefox with Selenium
    |-- tests: one test module per module
    |-- notebooks: exploratory data analysis
    |-- search: optional countries.csv and jobs.csv to search
    |-- data: one folder per exploration, see data/DATA.md
</pre>

### Console

Every exploration is identified by a `YYYYMMDDTHHMMSSZ` date string, its UTC start time. To run a new one:

```bash
uv run salary-exploration
```

First you can place in the `search` folder the files:

- `countries.csv`: list of the countries to search (column `Country`)
- `jobs.csv`: list of the jobs to search (column `Job`)

If no file is provided, a default list is used for demo purposes. The command then creates `country_job_salary.csv` by scraping the [payscale.com](https://www.payscale.com/) website with Firefox, so Firefox must be installed.

Finally the data is transformed to convert the salary from local currency to Euro and saved in `country_job_salary_transformed.csv`. Salaries already in Euro are converted offline; other currencies are converted with a Google search.

Passing the date string of an existing exploration skips the scraping and only redoes the transformation:

```bash
uv run salary-exploration --date_string 20260310T115628Z
```

![Flowchart](images/flowchart.png)

Flowchart generated from [images/flowchart.dot](images/flowchart.dot) with [Graphviz](https://graphviz.org/). The white arrow indicates a flow of data while the black one indicates a call of functionalities.

### Web app

```bash
uv run python dash_app.py
```

The default url to connect to it is http://127.0.0.1:8050/.

## Results

The dash application:

![Home](images/home.png)

Using the dropdown menu it is possible to select the exploration to visualize.

## List of activities

In the [TODO.md](TODO.md) file you can find the list of tasks and ongoing activities.

## Licensing and Acknowledgements

Have a look at [LICENSE.md](LICENSE.md) and many thanks to [payscale.com](https://www.payscale.com/) for the data. Payscale offers a wide variety of products and services in compensation technology. Check it out.

## Outro

I hope this repository was interesting and thank you for taking the time to check it out. On my website you can find an [article](https://www.simonerigoni.net/) about it, on Medium a [story](https://medium.com/@simone-rigoni01/salary-exploration-with-python-and-payscale-data-786e5557bcbc) and on my Blogspot you can find the same [post](https://simonerigoni01.blogspot.com/) in Italian. Let me know if you have any question and if you like the content that I create feel free to [buy me a coffee](https://www.buymeacoffee.com/simonerigoni).
