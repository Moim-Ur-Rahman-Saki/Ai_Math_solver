from sympy import Basic

from reasoning.tree_node import TreeNode


class ExpressionTree:

    def build(self, expr):

        return self._build(expr)

    def _build(self, expr):

        node = TreeNode(

            name=type(expr).__name__,

            value=str(expr),

        )

        if isinstance(expr, Basic):

            for arg in expr.args:

                node.children.append(

                    self._build(arg)

                )

        return node