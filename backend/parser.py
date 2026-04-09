class ASTNode:
    pass

class NumberNode(ASTNode):
    def __init__(self, value):
        self.value = value
    
    def __repr__(self):
        return f"Num({self.value})"

class VariableNode(ASTNode):
    def __init__(self, name):
        self.name = name
    
    def __repr__(self):
        return f"Var({self.name})"

class BinaryOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right
    
    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = self.tokens[self.pos]
    
    def advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current_token = self.tokens[self.pos]
    
    def parse(self):
        return self.expr()
    
    # Grammar:
    # expr   -> term ((PLUS|MINUS) term)*
    # term   -> factor ((MUL|DIV) factor)*
    # factor -> power (POW power)*
    # power  -> NUMBER | ID | LPAREN expr RPAREN
    
    def expr(self):
        node = self.term()
        
        while self.current_token.type in ('PLUS', 'MINUS'):
            op = self.current_token.value
            self.advance()
            node = BinaryOpNode(node, op, self.term())
        
        return node
    
    def term(self):
        node = self.factor()
        
        while self.current_token.type in ('MUL', 'DIV'):
            op = self.current_token.value
            self.advance()
            node = BinaryOpNode(node, op, self.factor())
        
        return node
    
    def factor(self):
        node = self.power()
        
        while self.current_token.type == 'POW':
            op = self.current_token.value
            self.advance()
            node = BinaryOpNode(node, op, self.power())
        
        return node
    
    def power(self):
        token = self.current_token
        
        if token.type == 'NUMBER':
            self.advance()
            return NumberNode(token.value)
        
        elif token.type == 'ID':
            self.advance()
            return VariableNode(token.value)
        
        elif token.type == 'LPAREN':
            self.advance()
            node = self.expr()
            if self.current_token.type != 'RPAREN':
                raise SyntaxError("Expected ')'")
            self.advance()
            return node
        
        raise SyntaxError(f"Unexpected token: {token}")

def ast_to_tree_data(node, node_id=0):
    """Convert AST to tree structure for visualization"""
    nodes = []
    edges = []
    
    def traverse(n, current_id):
        nonlocal node_id
        
        if isinstance(n, NumberNode):
            nodes.append({
                'id': current_id,
                'label': str(n.value),
                'color': '#ffeb3b',
                'shape': 'box'
            })
            return current_id
        
        elif isinstance(n, VariableNode):
            nodes.append({
                'id': current_id,
                'label': n.name,
                'color': '#4caf50',
                'shape': 'box'
            })
            return current_id
        
        elif isinstance(n, BinaryOpNode):
            nodes.append({
                'id': current_id,
                'label': n.op,
                'color': '#2196f3',
                'shape': 'circle'
            })
            
            # Left child
            node_id += 1
            left_id = node_id
            traverse(n.left, left_id)
            edges.append({
                'from': current_id,
                'to': left_id,
                'label': 'L'
            })
            
            # Right child
            node_id += 1
            right_id = node_id
            traverse(n.right, right_id)
            edges.append({
                'from': current_id,
                'to': right_id,
                'label': 'R'
            })
            
            return current_id
    
    traverse(node, node_id)
    return {'nodes': nodes, 'edges': edges}