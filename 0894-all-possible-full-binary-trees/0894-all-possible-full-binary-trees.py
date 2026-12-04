# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

  def allPossibleFBT(self, n: int) -> list[TreeNode | None]:
    if n % 2 == 0:
      return []

    memo: dict[int, list[TreeNode]] = {1: [TreeNode(0)]}

    def build(nodes: int) -> list[TreeNode]:
      if nodes in memo:
        return memo[nodes]

      result: list[TreeNode] = []
      for left_count in range(1, nodes - 1, 2):
        right_count = nodes - 1 - left_count
        left_trees = build(left_count)
        right_trees = build(right_count)

        for left in left_trees:
          for right in right_trees:
            result.append(TreeNode(0, left, right))

      memo[nodes] = result
      return result

    return build(n)