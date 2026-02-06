from binary_tree.tree_ops import print_tree
from binary_tree.yaml_utils import build_tree_from_yaml, write_tree_to_yaml

root = build_tree_from_yaml("examples/test.yaml")
print_tree(root)

write_tree_to_yaml(root, "examples/output.yaml")
print("output.yaml file created")
