from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="utils-toolkit",
    version="1.0.0",
    author="brucestudios",
    author_email="brucestudios@example.com",
    description="A collection of useful Python utility functions for common programming tasks",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/brucestudios/utils-toolkit",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    keywords="utility, helper, string, file, data, date, validation, math",
)