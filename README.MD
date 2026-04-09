# Expression Optimizer & Evaluator

## Features
- Lexical analysis with regex-based tokenization
- Recursive descent parser with precedence handling
- DAG-based common subexpression elimination
- Algebraic optimizations (constant folding, identity rules)
- 3-address code generation

## Tech Stack
- Backend: Python (Flask)
- Frontend: HTML/CSS/JavaScript (Vis.js for graphs)

## Installation
```bash
pip install -r requirements.txt
python backend/app.py