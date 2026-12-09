class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def balanceBST(self, root):
        nodes = []

        # Step 1: Collect nodes in sorted order via in-order traversal
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            nodes.append(node)
            inorder(node.right)

        # Step 2: Rebuild a height-balanced BST from the sorted nodes
        def build(left, right):
            if left > right:
                return None
            mid = (left + right) // 2
            curr = nodes[mid]
            curr.left = build(left, mid - 1)
            curr.right = build(mid + 1, right)
            return curr

        inorder(root)
        return build(0, len(nodes) - 1)
