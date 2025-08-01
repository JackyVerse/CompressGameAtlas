#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for ImageCompressPython
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="imagecompresspython",
    version="1.0.0",
    author="Your Name",
    author_email="your-email@example.com",
    description="Professional image compression for spine animation atlases",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/ImageCompressPython",
    project_urls={
        "Bug Reports": "https://github.com/your-username/ImageCompressPython/issues",
        "Source": "https://github.com/your-username/ImageCompressPython",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Multimedia :: Graphics :: Graphics Conversion",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
        ],
    },
    entry_points={
        "console_scripts": [
            "compress-atlas=imagecompresspython.scripts.compress_atlas:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="image compression atlas spine animation game development",
) 