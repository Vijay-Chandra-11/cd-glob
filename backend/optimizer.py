from dag import DAGNode

class Optimizer:
    def __init__(self, dag_builder):
        self.dag_builder = dag_builder
        self.optimizations = []
    
    def optimize(self):
        self._constant_folding()
        self._algebraic_simplification()
        return self.optimizations
    
    def _constant_folding(self):
        for node in self.dag_builder.node_list:
            if node.op in ['+', '-', '*', '/']:
                if node.left.op == 'CONST' and node.right.op == 'CONST':
                    left_val = node.left.value
                    right_val = node.right.value
                    
                    if node.op == '+':
                        result = left_val + right_val
                    elif node.op == '-':
                        result = left_val - right_val
                    elif node.op == '*':
                        result = left_val * right_val
                    elif node.op == '/':
                        result = left_val / right_val if right_val != 0 else 'ERROR'
                    
                    self.optimizations.append({
                        'type': 'Constant Folding',
                        'before': f"{left_val} {node.op} {right_val}",
                        'after': str(result)
                    })
    
    def _algebraic_simplification(self):
        for node in self.dag_builder.node_list:
            # x + 0 = x
            if node.op == '+' and node.right.op == 'CONST' and node.right.value == 0:
                self.optimizations.append({
                    'type': 'Algebraic Simplification',
                    'rule': 'x + 0 = x',
                    'before': f"{node.left} + 0",
                    'after': str(node.left)
                })
            
            # x * 1 = x
            if node.op == '*' and node.right.op == 'CONST' and node.right.value == 1:
                self.optimizations.append({
                    'type': 'Algebraic Simplification',
                    'rule': 'x * 1 = x',
                    'before': f"{node.left} * 1",
                    'after': str(node.left)
                })
            
            # x * 0 = 0
            if node.op == '*' and node.right.op == 'CONST' and node.right.value == 0:
                self.optimizations.append({
                    'type': 'Algebraic Simplification',
                    'rule': 'x * 0 = 0',
                    'before': f"{node.left} * 0",
                    'after': '0'
                })