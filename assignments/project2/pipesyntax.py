import psycopg2
from graphviz import Digraph
import re

class GraphGenerator:
    def __init__(self, qep_plan):
        self.qep = qep_plan
        graph_attribute = {'bgcolor': 'white'}
        node_attribute = {'style': 'filled', 'color': 'black', 'fillcolor': 'white'}
        self.graph = Digraph(graph_attr=graph_attribute, node_attr=node_attribute)
        self.color_mapping = {
            "red": ["Seq Scan", "Index Scan", "Bitmap Heap Scan", "FROM", "TABLE", "VALUES", "CTE", "WITH", "UNION", "UNION ALL", "INTERSECT", "EXCEPT"],
            "blue": ["Aggregate", "GROUP BY", "HAVING", "DISTINCT", "COUNT", "SUM", "AVG", "MIN", "MAX"],
            "green": ["Sort", "ORDER BY", "LIMIT", "OFFSET"],
            "purple": ["Hash Join", "Merge Join", "Nested Loop", "JOIN", "INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN", "CROSS JOIN", "WHERE", "AND", "OR", "EXISTS", "ANY", "ALL", "IN", "NOT IN", "LIKE", "ILIKE", "SIMILAR TO"],
            "orange": ["Gather Merge", "Parallel Processing", "Gather", "Parallel Seq Scan", "Parallel Index Scan"]
        }

    def build_dot(self, qep, parent=None, seq=1):
        node_id = str(hash(str(qep)))
        node_type = qep['Node Type']
        label = f"{node_type} (Cost: {qep['Total Cost']:.2f})"
        if 'Relation Name' in qep:
            label += f"\nRelation Name: {qep['Relation Name']}"
        shape = 'box'
        node_attributes = {'shape': shape}
        for color, keywords in self.color_mapping.items():
            if node_type.upper() in [k.upper() for k in keywords]:
                node_attributes['fillcolor'] = color
                break
        self.graph.node(node_id, label, **node_attributes)
        if parent is not None:
            self.graph.edge(node_id, parent)
        if 'Plans' in qep:
            for i, plan in enumerate(qep['Plans']):
                self.build_dot(plan, node_id, i + 1)

    def generate_graph(self, query_plan, format='png', view=False):
        self.build_dot(self.qep)
        self.graph.attr('node', shape='box')
        self.graph.graph_attr['rankdir'] = 'BT'
        self.graph.render(query_plan, format=format, view=view)

class PipeSyntaxFormatter:
    def __init__(self, qep_plan):
        self.qep = qep_plan

    def format_query_plan_pipe_syntax(self, sql_query):
        plan = self.qep
        if not plan:
            return "Could not retrieve query plan."

        pipe_lines = []
        max_indent_level = self._calculate_max_indent_level(plan)
        node_map = {}
        self._process_plan_node_bottom_up(plan, pipe_lines, 0, max_indent_level, node_map)
        return "\n".join(pipe_lines)

    def _process_plan_node_bottom_up(self, node, pipe_lines, indent_level, max_indent_level, node_map):
        if "Plans" in node:
            for child in node["Plans"]:
                self._process_plan_node_bottom_up(child, pipe_lines, indent_level + 1, max_indent_level, node_map)

        reversed_indent = max_indent_level - indent_level + 1
        indent = ">" * reversed_indent if reversed_indent > 0 else ""
        node_type = node.get("Node Type", "Unknown Node")
        relation = node.get("Relation Name", "")
        filter_str = node.get("Filter", "")
        group_keys = node.get("Group Key", [])
        aggregate_str = node.get("Aggregates", [])
        sort_keys = node.get("Sort Key", [])
        join_type = node.get("Join Type", "")
        cost = node.get("Total Cost", "N/A")

        sql_clause = ""
        if node_type in ["Seq Scan", "Index Scan", "Bitmap Heap Scan"]:
            sql_clause = f"FROM {relation}"
        elif node_type == "Aggregate" and group_keys:
            sql_clause = f"GROUP BY {', '.join(group_keys)}"
        elif node_type == "Sort" and sort_keys:
            sql_clause = f"ORDER BY {', '.join(sort_keys)}"
        elif node_type in ["Hash Join", "Merge Join", "Nested Loop"]:
            sql_clause = f"JOIN ({join_type.upper()})"
        elif node_type == "Gather Merge":
            sql_clause = "Parallel Processing (Gather Merge)"

        pipe_line = f"{indent}{sql_clause} ({node_type}, cost: {cost})"
        pipe_lines.append(pipe_line)
        node_map[node_type] = node

    def _calculate_max_indent_level(self, node, current_level=0):
        max_level = current_level
        if "Plans" in node:
            for child in node["Plans"]:
                max_level = max(max_level, self._calculate_max_indent_level(child, current_level + 1))
        return max_level
    