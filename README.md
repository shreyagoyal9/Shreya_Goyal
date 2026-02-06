# Binary Tree with YAML Integration

Binary Tree implementation in Python with YAML import/export, developed as part of the OpenFOAM GUI Internship screening task (FOSSEE).

# About the Project

This project was developed for the OpenFOAM GUI Internship screening task under FOSSEE.
The goal is to demonstrate:

Clean and readable Python code

Proper implementation of a core data structure (Binary Tree)

File handling using YAML

Basic software engineering practices such as modular design and testing

The focus is on clarity, correctness, and maintainability, rather than unnecessary complexity.

# Project Overview

The project implements a Binary Tree data structure with utilities to:

Construct and modify trees using path-based notation (L / R)

Import a tree structure from a YAML file

Export the tree structure back to a YAML file

Validate functionality using unit tests

# Features

Binary Tree implementation using Python classes

Add, edit, and delete nodes using path notation (L / R)

Pretty-print the binary tree structure

Build a binary tree from a YAML file

Export the binary tree structure to a YAML file

Unit tests covering core functionality

# Project Structure (example)
.
├── binary_tree/
│   ├── __init__.py
│   ├── tree.py
│   ├── yaml_utils.py
├── tests/
│   ├── test_tree.py
├── examples/
│   ├── input_tree.yaml
│   ├── output_tree.yaml
├── README.md
├── setup.py
└── pyproject.toml


(Structure may vary slightly depending on implementation.)

# Installation

Clone the repository and install the package locally:

git clone https://github.com/shreyagoyal9/Shreya_Goyal.git
cd Shreya_Goyal
python -m pip install .

# Usage
Creating a Binary Tree

You can create and modify a binary tree programmatically using path notation:

from binary_tree.tree import BinaryTree

tree = BinaryTree()
tree.add_node("A", "")
tree.add_node("B", "L")
tree.add_node("C", "R")

tree.pretty_print()

Import Tree from YAML
from binary_tree.yaml_utils import load_tree_from_yaml

tree = load_tree_from_yaml("input_tree.yaml")
tree.pretty_print()

Export Tree to YAML
from binary_tree.yaml_utils import save_tree_to_yaml

save_tree_to_yaml(tree, "output_tree.yaml")

# Running Tests

Unit tests are provided to validate the core functionality:

python -m unittest discover tests

# Design Choices

Path-based notation (L / R) is used for simplicity and clarity

YAML is chosen for human-readable tree representation

Code prioritizes readability and correctness over optimization

# Purpose

This project is intended to demonstrate:

Understanding of data structures

Python programming fundamentals

File handling using YAML

Writing maintainable and testable code

# Author

Shreya Goyal
GitHub: shreyagoyal9

