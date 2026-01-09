"""Package setup."""
from setuptools import setup, find_packages

setup(
    name="expense-tracker",
    version="0.1.0",
    description="A command-line personal expense tracker.",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "expense=expense_tracker.cli:main",
        ],
    },
)
