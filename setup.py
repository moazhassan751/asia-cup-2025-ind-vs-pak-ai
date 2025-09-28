#!/usr/bin/env python3
"""
Setup script for Cricket AI Predictor
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="cricket-ai-predictor",
    version="3.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Professional Cricket Match Prediction System using Advanced AI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/cricket-ai-predictor",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/cricket-ai-predictor/issues",
        "Documentation": "https://github.com/yourusername/cricket-ai-predictor/wiki",
        "Source Code": "https://github.com/yourusername/cricket-ai-predictor",
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Sports/Entertainment",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.950",
        ],
        "docs": [
            "sphinx>=4.0",
            "sphinx-rtd-theme>=1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "cricket-predictor=streamlit_cricket_app:main",
        ],
    },
    include_package_data=True,
    keywords="cricket, prediction, machine learning, sports analytics, AI",
    license="MIT",
)