# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from lexer import Lexer
# from parser import Parser
# from dag import DAGBuilder
# from optimizer import Optimizer
# from code_generator import CodeGenerator

# app = Flask(__name__)
# CORS(app)

# @app.route('/compile', methods=['POST'])
# def compile_expression():
#     try:
#         data = request.json
#         expression = data.get('expression', '')
        
#         # Step 1: Lexical Analysis
#         lexer = Lexer(expression)
#         tokens = lexer.tokenize()
        
#         # Step 2: Parsing
#         parser = Parser(tokens)
#         ast = parser.parse()
        
#         # Step 3: DAG Construction
#         dag_builder = DAGBuilder()
#         dag_builder.build(ast)
        
#         # Step 4: Optimization
#         optimizer = Optimizer(dag_builder)
#         optimizations = optimizer.optimize()
        
#         # Step 5: Code Generation
#         code_gen = CodeGenerator(dag_builder)
#         code = code_gen.generate()
        
#         return jsonify({
#             'success': True,
#             'tokens': [{'type': t.type, 'value': str(t.value)} for t in tokens[:-1]],
#             'ast': str(ast),
#             'dag': dag_builder.get_graph_data(),
#             'optimizations': optimizations,
#             'code': code
#         })
    
#     except Exception as e:
#         return jsonify({
#             'success': False,
#             'error': str(e)
#         })

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)





from flask import Flask, request, jsonify
from flask_cors import CORS
from lexer import Lexer
from parser import Parser, ast_to_tree_data
from dag import DAGBuilder
from optimizer import Optimizer
from code_generator import CodeGenerator

app = Flask(__name__)
CORS(app)

@app.route('/compile', methods=['POST'])
def compile_expression():
    try:
        data = request.json
        expression = data.get('expression', '')
        
        # Step 1: Lexical Analysis
        lexer = Lexer(expression)
        tokens = lexer.tokenize()
        
        # Step 2: Parsing
        parser = Parser(tokens)
        ast = parser.parse()
        
        # Step 3: DAG Construction
        dag_builder = DAGBuilder()
        dag_builder.build(ast)
        
        # Step 4: Optimization
        optimizer = Optimizer(dag_builder)
        optimizations = optimizer.optimize()
        
        # Step 5: Code Generation
        code_gen = CodeGenerator(dag_builder)
        code = code_gen.generate()
        
        return jsonify({
            'success': True,
            'tokens': [{'type': t.type, 'value': str(t.value)} for t in tokens[:-1]],
            'ast_text': str(ast),
            'ast_tree': ast_to_tree_data(ast),  # NEW: Tree structure
            'dag': dag_builder.get_graph_data(),
            'optimizations': optimizations,
            'code': code
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)