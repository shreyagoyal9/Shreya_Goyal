"""
yaml_utils.py

This file contains utility functions to convert a binary tree
to and from YAML format.

Author: Shreya Goyal
B.Tech CSE (AI/ML), VIT Bhopal
CGPA: 9.27
"""

import yaml
from binary_tree.node import Node


def build_tree_from_dict(data):
    """
    Recursively builds a binary tree from a Python dictionary.
    This function is mainly used internally after reading YAML.
    """
    if data is None:
        return None

    # Create the current node using the value field
    node = Node(data.get("value"))

    # Recursively build left and right subtrees if present
    if "left" in data:
        node.left = build_tree_from_dict(data["left"])
    if "right" in data:
        node.right = build_tree_from_dict(data["right"])

    return node


def build_tree_from_yaml(file_path):
    """
    Reads a YAML file from the given path and builds
    the corresponding binary tree.
    """
    with open(file_path, "r") as file:
        data = yaml.safe_load(file)

    return build_tree_from_dict(data)


def tree_to_dict(root):
    """
    Converts a binary tree into a dictionary representation.
    This dictionary can later be written back into a YAML file.
    """
    if root is None:
        return None

    result = {"value": root.value}

    # Convert left and right subtrees recursively
    if root.left:
        result["left"] = tree_to_dict(root.left)
    if root.right:
        result["right"] = tree_to_dict(root.right)

    return result


def write_tree_to_yaml(root, file_path):
    """
    Writes the binary tree structure into a YAML file.
    """
    data = tree_to_dict(root)

    # sort_keys=False is used to preserve logical ordering
    with open(file_path, "w") as file:
        yaml.dump(data, file, sort_keys=False)
