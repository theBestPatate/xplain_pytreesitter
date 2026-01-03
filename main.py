"""
Parses tree-sitter grammar.json to extract public node types and fields,
generating a sample query for each node type.
"""

import json
import sys
from pathlib import Path
from urllib.request import urlopen


def extract_fields_and_symbols(rule_def, fields):
    """Recursively extract public field names from a rule definition."""
    if not isinstance(rule_def, dict):
        return

    rule_type = rule_def.get("type")

    if rule_type == "FIELD":
        field_name = rule_def.get("name")
        # Ignore internal fields starting with "_"
        if field_name and not field_name.startswith("_"):
            fields.add(field_name)

        content = rule_def.get("content")
        if content:
            extract_fields_and_symbols(content, fields)
        return

    # Structural nodes that might contain fields
    container_types = [
        "SEQ",
        "CHOICE",
        "REPEAT",
        "REPEAT1",
        "PREC",
        "PREC_LEFT",
        "PREC_RIGHT",
        "PREC_DYNAMIC",
        "TOKEN",
        "IMMEDIATE_TOKEN",
        "ALIAS",
    ]

    if rule_type in container_types:
        members = rule_def.get("members", [])
        for member in members:
            extract_fields_and_symbols(member, fields)

        content = rule_def.get("content")
        if content:
            extract_fields_and_symbols(content, fields)

        value = rule_def.get("value")
        if value:
            extract_fields_and_symbols(value, fields)


def generate_optional_query(node_type, fields):
    """Generates a query where all public fields are optional wildcards."""
    if not fields:
        return f"({node_type}) @{node_type}"

    lines = [f"({node_type}"]
    for field in sorted(fields):
        lines.append(f"  {field}: (_)? @{field}")
    lines.append(f") @{node_type}")
    return "\n".join(lines)


def main():
    grammar_url = "https://raw.githubusercontent.com/tree-sitter/tree-sitter-python/master/src/grammar.json"
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    print(f"Fetching grammar...")
    try:
        with urlopen(grammar_url) as response:
            grammar_data = json.loads(response.read().decode("utf-8"))
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    rules = grammar_data.get("rules", {})
    node_fields = {}
    queries = {}

    for node_type, rule_def in rules.items():
        # Ignore internal/hidden node types starting with "_"
        if node_type.startswith("_"):
            continue

        fields = set()
        extract_fields_and_symbols(rule_def, fields)

        sorted_fields = sorted(list(fields))
        node_fields[node_type] = sorted_fields

        queries[node_type] = {
            "query": generate_optional_query(node_type, fields),
            "fields": sorted_fields,
        }

    # Output 1: node_fields.json
    with open(output_dir / "node_fields.json", "w") as f:
        json.dump(node_fields, f, indent=2)

    # Output 2: queries.json
    with open(output_dir / "queries.json", "w") as f:
        json.dump(queries, f, indent=2)

    print(f"Done! Files saved to {output_dir.absolute()}")
    print(f"Processed {len(node_fields)} public nodes.")


if __name__ == "__main__":
    main()
