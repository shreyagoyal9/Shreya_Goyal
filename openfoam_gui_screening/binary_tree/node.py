"""
node.py

Defines the Node class used for building the binary tree.

Author: Shreya Goyal
B.Tech CSE (AI/ML), VIT Bhopal
CGPA: 9.27
"""


class Node:
    def __init__(self, value):
        # Value stored in the current node
        self.value = value

        # Pointers to left and right child nodes
        self.left = None
        self.right = None
