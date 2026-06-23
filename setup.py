from setuptools import setup, find_packages

setup(
    name="dataScienceProject",
    version="0.0.1",
    author="Your Name",
    description="A small Python package for the data science project",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)