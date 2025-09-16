#!/usr/bin/env python3
"""
Setup script for Unreal Engine Synoptic Rigger
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("UnrealSynopticRigger_README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="unreal-synoptic-rigger",
    version="1.0.0",
    author="Mark G",
    author_email="mark@example.com",  # Replace with your email
    description="A comprehensive rigging tool for Unreal Engine inspired by Blur Studio's Synoptic system",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/unreal-synoptic-rigger",  # Replace with your GitHub URL
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Multimedia :: Graphics :: 3D Modeling",
        "Topic :: Multimedia :: Graphics :: 3D Rendering",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "black>=21.0.0",
            "flake8>=3.8.0",
            "mypy>=0.800",
        ],
    },
    entry_points={
        "console_scripts": [
            "unreal-synoptic-rigger=UnrealSynopticRigger:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="unreal-engine, rigging, animation, 3d, character, control-rig, synoptic, blur-studio",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/unreal-synoptic-rigger/issues",
        "Source": "https://github.com/yourusername/unreal-synoptic-rigger",
        "Documentation": "https://github.com/yourusername/unreal-synoptic-rigger#readme",
    },
)
