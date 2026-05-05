import ast

class EnergyVisitor(ast.NodeVisitor):
    def __init__(self):
        self.line_scores = {}
        self.loop_depth = 0
        self.warnings = []

    def add_score(self, lineno, score):
        if lineno not in self.line_scores:
            self.line_scores[lineno] = 0
        self.line_scores[lineno] += score

    def visit_For(self, node):
        self.loop_depth += 1
        self.add_score(node.lineno, 10 * self.loop_depth)
        self.generic_visit(node)
        self.loop_depth -= 1

    def visit_While(self, node):
        self.loop_depth += 1
        self.add_score(node.lineno, 10 * self.loop_depth)
        self.generic_visit(node)
        self.loop_depth -= 1

    def visit_Call(self, node):
        cost = 5
        
        if isinstance(node.func, ast.Name):
            if node.func.id in ['print', 'open', 'input']:
                cost = 20
                if self.loop_depth > 0:
                    self.warnings.append(
                        f"Line {node.lineno}: Move '{node.func.id}' outside loop"
                    )

        multiplier = (2 ** self.loop_depth) if self.loop_depth > 0 else 1
        self.add_score(node.lineno, cost * multiplier)

        self.generic_visit(node)