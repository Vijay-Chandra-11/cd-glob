class CodeGenerator:
    def __init__(self, dag_builder):
        self.dag_builder = dag_builder
        self.code = []
        self.temp_counter = 0
        self.node_temps = {}
    
    def generate(self):
        root = self.dag_builder.node_list[-1] if self.dag_builder.node_list else None
        if root:
            result_temp = self._generate_recursive(root)
            self.code.append(f"RESULT = {result_temp}")
        return self.code
    
    def _generate_recursive(self, node):
        if node.id in self.node_temps:
            return self.node_temps[node.id]
        
        if node.op == 'CONST':
            return str(node.value)
        
        elif node.op == 'VAR':
            return node.value
        
        else:
            left_temp = self._generate_recursive(node.left)
            right_temp = self._generate_recursive(node.right)
            
            temp = f"t{self.temp_counter}"
            self.temp_counter += 1
            
            self.code.append(f"{temp} = {left_temp} {node.op} {right_temp}")
            self.node_temps[node.id] = temp
            return temp