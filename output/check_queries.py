"""
Test all generated Tree-sitter queries using the modern QueryCursor API.
"""

import json
import tree_sitter_python as tspython
from tree_sitter import Language, Parser, Query, QueryCursor


def run_tests():
    # 1. Setup Language and Parser
    PY_LANGUAGE = Language(tspython.language())
    parser = Parser(PY_LANGUAGE)

    # 2. Load generated queries and the target reference file
    try:
        with open("queries.json", "r") as f:
            queries_data = json.load(f)
        with open("query_target.py", "r") as f:
            source_code = f.read()
    except FileNotFoundError as e:
        print(f"Error: Required file missing - {e}")
        return

    # 3. Parse the reference file
    tree = parser.parse(bytes(source_code, "utf8"))

    results = {"passed": [], "failed": [], "errors": []}

    print(f"Running tests against {len(queries_data)} node types...\n")

    for node_type, data in queries_data.items():
        query_text = data["query"]

        try:
            # Create the Query object
            ts_query = Query(PY_LANGUAGE, query_text)

            # Execute the query using the cursor
            # captures() returns a list of (Node, capture_index) tuples

            query_cursor = QueryCursor(ts_query)
            captures = query_cursor.captures(tree.root_node)

            if len(captures) > 0:
                results["passed"].append(node_type)
            else:
                results["failed"].append(node_type)

        except Exception as e:
            results["errors"].append((node_type, str(e)))

    # 4. Final Report
    print(f"{'=' * 40}")
    print("TEST SUMMARY")
    print(f"{'=' * 40}")
    print(f"✓ Passed: {len(results['passed'])}")
    print(f"✗ Failed: {len(results['failed'])}")
    print(f"⚠ Errors: {len(results['errors'])}")

    if results["failed"]:
        print("\n[!] These nodes were not found in query_target.py:")
        for node in sorted(results["failed"]):
            print(f"  - {node}")

    if results["errors"]:
        print("\n[!] These queries have syntax errors (check grammar version):")
        for node, err in results["errors"]:
            print(f"  - {node}: {err}")


if __name__ == "__main__":
    run_tests()
