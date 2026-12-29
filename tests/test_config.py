"""Unit tests of the config module."""

import runpy

import pytest

from salary_exploration import config

# Printed by `python -m salary_exploration.config`, in definition order.
CONSTANTS = [
    "PROJECT_NAME",
    "DATA_FOLDER",
    "SEARCH_FOLDER",
    "COUNTRY_JOB_SALARY_FILENAME",
    "COUNTRY_JOB_SALARY_TRANSFORMED_FILENAME",
    "COUNTRIES_FILENAME",
    "JOBS_FILENAME",
    "COUNTRY_CODE_COUNTRIES_FILENAME",
    "DATETIME_FORMAT",
    "DEFAULT_COUNTRY_SEARCH",
    "DEFAULT_COUNTRIES_SEARCH",
    "DEFAULT_JOB_SEARCH",
    "DEFAULT_JOBS_SEARCH",
    "SLEEP_TIME",
]


def test_filenames():
    assert config.COUNTRY_JOB_SALARY_FILENAME == "country_job_salary.csv"
    assert config.COUNTRY_JOB_SALARY_TRANSFORMED_FILENAME == "country_job_salary_transformed.csv"
    assert config.COUNTRY_CODE_COUNTRIES_FILENAME == "country_code_countries.pk"


def test_folders_are_relative_to_the_project_folder():
    assert str(config.DATA_FOLDER) == "data"
    assert str(config.SEARCH_FOLDER) == "search"


def test_default_searches_start_with_the_default_country_and_job():
    assert config.DEFAULT_COUNTRIES_SEARCH[0] == config.DEFAULT_COUNTRY_SEARCH
    assert config.DEFAULT_JOBS_SEARCH[0] == config.DEFAULT_JOB_SEARCH


def test_python_dash_m_prints_constants(capsys: pytest.CaptureFixture[str]) -> None:
    """python -m salary_exploration.config prints each constant's name and value."""
    runpy.run_module("salary_exploration.config", run_name="__main__")
    lines = capsys.readouterr().out.splitlines()
    expected = ["Config"] + [f"{name} = {getattr(config, name)!r}" for name in CONSTANTS]
    assert lines == expected
