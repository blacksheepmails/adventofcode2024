from graphviz import Digraph

rules = []
with open('day_twenty_four_graph_input.txt', 'r') as f:
    for line in f.readlines():
        line = line.strip()
        rules.append(line)

dot = Digraph(format='png')
dot.attr(rankdir='LR')

# Gate-specific visual styles
styles = {
    "AND": {"shape": "box", "style": "filled", "fillcolor": "lightblue"},
    "OR": {"shape": "ellipse", "style": "filled", "fillcolor": "lightgreen"},
    "XOR": {"shape": "diamond", "style": "filled", "fillcolor": "lightcoral"},
}

for rule in rules:
    left, right = rule.split("->")
    expr = left.strip()
    output = right.strip()
    a, op, b = expr.split()

    gate_name = 'gate_' + output
    style = styles.get(op, {"shape": "box"})
    dot.node(gate_name, op, **style)

    dot.edge(a, gate_name)
    dot.edge(b, gate_name)
    dot.edge(gate_name, output)

dot.render("logic_circuit_styled", view=True)