class DAGNode:
    node_counter = 0
    
    def __init__(self, op, left=None, right=None, value=None):
        self.id = DAGNode.node_counter
        DAGNode.node_counter += 1
        self.op = op
        self.left = left
        self.right = right
        self.value = value
    
    def __repr__(self):
        if self.op == 'CONST':
            return f"N{self.id}[{self.value}]"
        elif self.op == 'VAR':
            return f"N{self.id}[{self.value}]"
        return f"N{self.id}[{self.op}]"

class DAGBuilder:
    def __init__(self):
        self.nodes = {}
        self.node_list = []
        DAGNode.node_counter = 0
    
    def build(self, ast):
        return self._build_recursive(ast)
    
    def _build_recursive(self, node):
        from parser import NumberNode, VariableNode, BinaryOpNode
        
        if isinstance(node, NumberNode):
            key = ('CONST', node.value)
            if key not in self.nodes:
                dag_node = DAGNode('CONST', value=node.value)
                self.nodes[key] = dag_node
                self.node_list.append(dag_node)
            return self.nodes[key]
        
        elif isinstance(node, VariableNode):
            key = ('VAR', node.name)
            if key not in self.nodes:
                dag_node = DAGNode('VAR', value=node.name)
                self.nodes[key] = dag_node
                self.node_list.append(dag_node)
            return self.nodes[key]
        
        elif isinstance(node, BinaryOpNode):
            left = self._build_recursive(node.left)
            right = self._build_recursive(node.right)
            
            key = (node.op, left.id, right.id)
            if key not in self.nodes:
                dag_node = DAGNode(node.op, left, right)
                self.nodes[key] = dag_node
                self.node_list.append(dag_node)
            return self.nodes[key]
    
    def get_graph_data(self):
        nodes = []
        edges = []
        
        for dag_node in self.node_list:
            if dag_node.op == 'CONST':
                nodes.append({'id': dag_node.id, 'label': str(dag_node.value)})
            elif dag_node.op == 'VAR':
                nodes.append({'id': dag_node.id, 'label': dag_node.value})
            else:
                nodes.append({'id': dag_node.id, 'label': dag_node.op})
                edges.append({'from': dag_node.id, 'to': dag_node.left.id, 'label': 'L'})
                edges.append({'from': dag_node.id, 'to': dag_node.right.id, 'label': 'R'})
        
        return {'nodes': nodes, 'edges': edges}