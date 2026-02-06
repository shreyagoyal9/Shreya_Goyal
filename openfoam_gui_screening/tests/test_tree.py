"""
test_tree.py

Basic unit tests to verify core functionality
of the binary tree implementation.

Author: Shreya Goyal
B.Tech CSE (AI/ML), VIT Bhopal
CGPA: 9.27
"""

from binary_tree.node import Node
from binary_tree.tree_ops import add_node_by_path, edit_node_value
from binary_tree.yaml_utils import tree_to_dict


def test_add_node():
    # Test adding left and right child nodes
    root = Node(1)
    add_node_by_path(root, "L", 2)
    add_node_by_path(root, "R", 3)

    assert root.left.value == 2
    assert root.right.value == 3


def test_edit_node():
    # Test updating the value of an existing node
    root = Node(10)
    add_node_by_path(root, "L", 5)

    edit_node_value(root, "L", 20)
    assert root.left.value == 20


def test_tree_to_dict():
    # Test conversion of tree structure to dictionary
    root = Node(1)
    add_node_by_path(root, "L", 2)

    result = tree_to_dict(root)
    assert result["value"] == 1
    assert result["left"]["value"] == 2
