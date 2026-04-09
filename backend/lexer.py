import re

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        
    def tokenize(self):
        tokens = []
        token_specification = [
            ('NUMBER',   r'\d+(\.\d+)?'),   # Integer or decimal
            ('ID',       r'[a-zA-Z_]\w*'),  # Identifiers
            ('PLUS',     r'\+'),
            ('MINUS',    r'-'),
            ('MUL',      r'\*'),
            ('DIV',      r'/'),
            ('POW',      r'\^'),
            ('LPAREN',   r'\('),
            ('RPAREN',   r'\)'),
            ('SKIP',     r'[ \t]+'),        # Skip whitespace
            ('MISMATCH', r'.'),             # Any other character
        ]
        
        tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_specification)
        
        for match in re.finditer(tok_regex, self.text):
            kind = match.lastgroup
            value = match.group()
            
            if kind == 'NUMBER':
                tokens.append(Token('NUMBER', float(value) if '.' in value else int(value)))
            elif kind == 'ID':
                tokens.append(Token('ID', value))
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise SyntaxError(f'Unexpected character: {value}')
            else:
                tokens.append(Token(kind, value))
        
        tokens.append(Token('EOF', None))
        return tokens