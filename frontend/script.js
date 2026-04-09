// function setExample(expr) {
//     document.getElementById('expression').value = expr;
// }

// async function compile() {
//     const expression = document.getElementById('expression').value;
    
//     if (!expression.trim()) {
//         showError('Please enter an expression');
//         return;
//     }

//     try {
//         const response = await fetch('http://localhost:5000/compile', {
//             method: 'POST',
//             headers: {
//                 'Content-Type': 'application/json',
//             },
//             body: JSON.stringify({ expression })
//         });

//         const data = await response.json();

//         if (data.success) {
//             displayTokens(data.tokens);
//             displayAST(data.ast);
//             displayDAG(data.dag);
//             displayOptimizations(data.optimizations);
//             displayCode(data.code);
//             hideError();
//         } else {
//             showError(data.error);
//         }
//     } catch (error) {
//         showError('Failed to connect to backend: ' + error.message);
//     }
// }

// function displayTokens(tokens) {
//     const html = tokens.map(t => 
//         `<span class="token-item"><strong>${t.type}</strong>: ${t.value}</span>`
//     ).join('');
//     document.getElementById('tokens').innerHTML = html;
// }

// function displayAST(ast) {
//     document.getElementById('ast').innerHTML = `<pre>${ast}</pre>`;
// }

// function displayDAG(dag) {
//     const container = document.getElementById('dag');
    
//     const nodes = new vis.DataSet(dag.nodes.map(n => ({
//         id: n.id,
//         label: n.label,
//         color: n.label.match(/[a-z]/i) ? '#90caf9' : '#ffcc80'
//     })));

//     const edges = new vis.DataSet(dag.edges.map(e => ({
//         from: e.from,
//         to: e.to,
//         label: e.label,
//         arrows: 'to'
//     })));

//     const data = { nodes, edges };
//     const options = {
//         layout: {
//             hierarchical: {
//                 direction: 'UD',
//                 sortMethod: 'directed',
//                 levelSeparation: 100
//             }
//         },
//         physics: false,
//         nodes: {
//             shape: 'box',
//             font: { size: 16, color: '#333' }
//         },
//         edges: {
//             font: { size: 12, align: 'middle' }
//         }
//     };

//     new vis.Network(container, data, options);
// }

// function displayOptimizations(opts) {
//     if (opts.length === 0) {
//         document.getElementById('optimizations').innerHTML = 
//             '<p style="color: #999;">No optimizations applied</p>';
//         return;
//     }

//     const html = opts.map(o => `
//         <div class="opt-item">
//             <strong>${o.type}</strong><br>
//             ${o.rule ? `Rule: ${o.rule}<br>` : ''}
//             Before: <code>${o.before}</code><br>
//             After: <code>${o.after}</code>
//         </div>
//     `).join('');
    
//     document.getElementById('optimizations').innerHTML = html;
// }

// function displayCode(code) {
//     document.getElementById('code').innerHTML = code.join('\n');
// }

// function showError(msg) {
//     const errorDiv = document.getElementById('error');
//     errorDiv.textContent = '❌ Error: ' + msg;
//     errorDiv.style.display = 'block';
// }

// function hideError() {
//     document.getElementById('error').style.display = 'none';
// }



function setExample(expr) {
    document.getElementById('expression').value = expr;
}

async function compile() {
    const expression = document.getElementById('expression').value;
    
    if (!expression.trim()) {
        showError('Please enter an expression');
        return;
    }

    try {
        const response = await fetch('http://localhost:5000/compile', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ expression })
        });

        const data = await response.json();

        if (data.success) {
            displayTokens(data.tokens);
            displayASTText(data.ast_text);
            displayASTTree(data.ast_tree);  // NEW
            displayDAG(data.dag);
            displayOptimizations(data.optimizations);
            displayCode(data.code);
            hideError();
        } else {
            showError(data.error);
        }
    } catch (error) {
        showError('Failed to connect to backend: ' + error.message);
    }
}

function displayTokens(tokens) {
    const html = tokens.map(t => 
        `<span class="token-item"><strong>${t.type}</strong>: ${t.value}</span>`
    ).join('');
    document.getElementById('tokens').innerHTML = html;
}

function displayASTText(ast) {
    document.getElementById('ast-text').innerHTML = `<pre>${ast}</pre>`;
}

function displayASTTree(astTree) {
    const container = document.getElementById('ast-tree');
    
    const nodes = new vis.DataSet(astTree.nodes.map(n => ({
        id: n.id,
        label: n.label,
        color: n.color,
        shape: n.shape,
        font: { size: 16, color: '#fff', bold: true }
    })));

    const edges = new vis.DataSet(astTree.edges.map(e => ({
        from: e.from,
        to: e.to,
        label: e.label,
        arrows: 'to',
        color: { color: '#848484' }
    })));

    const data = { nodes, edges };
    const options = {
        layout: {
            hierarchical: {
                direction: 'UD',
                sortMethod: 'directed',
                nodeSpacing: 150,
                levelSeparation: 100
            }
        },
        physics: false,
        nodes: {
            borderWidth: 2,
            borderWidthSelected: 3,
            font: { size: 16, color: '#fff' }
        },
        edges: {
            font: { size: 14, align: 'middle' },
            smooth: { type: 'cubicBezier' }
        }
    };

    new vis.Network(container, data, options);
}

function displayDAG(dag) {
    const container = document.getElementById('dag');
    
    const nodes = new vis.DataSet(dag.nodes.map(n => ({
        id: n.id,
        label: n.label,
        color: n.label.match(/[a-z]/i) ? '#90caf9' : '#ffcc80',
        font: { size: 16, color: '#333' }
    })));

    const edges = new vis.DataSet(dag.edges.map(e => ({
        from: e.from,
        to: e.to,
        label: e.label,
        arrows: 'to'
    })));

    const data = { nodes, edges };
    const options = {
        layout: {
            hierarchical: {
                direction: 'UD',
                sortMethod: 'directed',
                nodeSpacing: 150,
                levelSeparation: 100
            }
        },
        physics: false,
        nodes: {
            shape: 'box',
            font: { size: 16, color: '#333' },
            borderWidth: 2
        },
        edges: {
            font: { size: 12, align: 'middle' }
        }
    };

    new vis.Network(container, data, options);
}

function displayOptimizations(opts) {
    if (opts.length === 0) {
        document.getElementById('optimizations').innerHTML = 
            '<p style="color: #999;">No optimizations applied</p>';
        return;
    }

    const html = opts.map(o => `
        <div class="opt-item">
            <strong>${o.type}</strong><br>
            ${o.rule ? `Rule: ${o.rule}<br>` : ''}
            Before: <code>${o.before}</code><br>
            After: <code>${o.after}</code>
        </div>
    `).join('');
    
    document.getElementById('optimizations').innerHTML = html;
}

function displayCode(code) {
    document.getElementById('code').innerHTML = code.join('\n');
}

function showError(msg) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = '❌ Error: ' + msg;
    errorDiv.style.display = 'block';
}

function hideError() {
    document.getElementById('error').style.display = 'none';
}