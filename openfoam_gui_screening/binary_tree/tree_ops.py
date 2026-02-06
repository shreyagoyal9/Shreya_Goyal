"""
tree_ops.py

This file contains helper functions to perform operations on a binary tree.
The tree is navigated using path notation ('L' for left, 'R' for right).

Author: Shreya Goyal
B.Tech CSE (AI/ML), VIT Bhopal
CGPA: 9.27
"""

from binary_tree.node import Node


def add_node_by_path(root, path, value):
    """
    Adds a new node to the binary tree using a path string.
    Example:
        'L'  -> left child
        'LR' -> left then right
    """
    current = root

    # Traverse the tree until the parent of the target node
    for direction in path[:-1]:
        if direction == "L":
            # Create intermediate node if it does not exist
            if current.left is None:
                current.left = Node(None)
            current = current.left

        elif direction == "R":
            # Create intermediate node if it does not exist
            if current.right is None:
                current.right = Node(None)
            current = current.right

        else:
            raise ValueError("Path must contain only 'L' or 'R'")

    # Insert the new node at the final position
    if path[-1] == "L":
        current.left = Node(value)
    elif path[-1] == "R":
        current.right = Node(value)
    else:
        raise ValueError("Path must contain only 'L' or 'R'")


def print_tree(root, level=0, prefix="Root:"):
    """
    Prints the binary tree in a readable and hierarchical format.
    """
    if root is None:
        return

    # Print current node with indentation based on tree level
    print(" " * (4 * level) + prefix + str(root.value))

    # Recursively print left and right subtrees
    if root.left:
        print_tree(root.left, level + 1, "L---")
    if root.right:
        print_tree(root.right, level + 1, "R---")


def edit_node_value(root, path, new_value):
    """
    Updates the value of a node located at the given path.
    """
    current = root

    # Traverse the tree according to the given path
    for direction in path:
        if current is None:
            raise ValueError("Invalid path")

        if direction == "L":
            current = current.left
        elif direction == "R":
            current = current.right
        else:
            raise ValueError("Path must contain only 'L' or 'R'")

    if current is None:
        raise ValueError("Invalid path")

    # Update the node value
    current.value = new_value


def delete_subtree(root, path):
    """
    Deletes a subtree starting from the given path.
    """
    # If path is empty, entire tree is removed
    if path == "":
        return None

    current = root
    parent = None
    last_direction = ""

    # Traverse to the target node
    for direction in path:
        parent = current
        last_direction = direction

        if direction == "L":
            current = current.left
        elif direction == "R":
            current = current.right
        else:
            raise ValueError("Path must contain only 'L' or 'R'")

        if current is None:
            raise ValueError("Invalid path")

    # Disconnect the subtree from its parent
    if last_direction == "L":
        parent.left = None
    elif last_direction == "R":
        parent.right = None

    return root
