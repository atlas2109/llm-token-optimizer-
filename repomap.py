import os
import ast
import argparse

def get_skeleton(file_path):
    """Extracts function and class signatures from a Python file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
        
        skeleton = []
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = ast.unparse(node.args)
                skeleton.append(f"def {node.name}({args}): ...")
            elif isinstance(node, ast.ClassDef):
                methods = [f"  def {n.name}(...): ..." for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
                skeleton.append(f"class {node.name}:\n" + "\n".join(methods))
        return "\n".join(skeleton)
    except Exception as e:
        return f"# Could not parse {file_path}: {e}"

def generate_map(root_dir=".", output_file="REPO_MAP.md"):
    repo_map = []
    # Ignore common non-source directories
    ignore = {'.git', '__pycache__', 'venv', 'node_modules', '.venv'}
    
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in ignore]
        for file in files:
            if file.endswith(".py") and file != os.path.basename(__file__):
                path = os.path.relpath(os.path.join(root, file), root_dir)
                repo_map.append(f"### File: {path}\n```python\n{get_skeleton(os.path.join(root, file))}\n```")
    
    with open(output_file, "w") as f:
        f.write("# Repository Skeleton\n\n" + "\n\n".join(repo_map))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a token-efficient map of your Python repo.")
    parser.add_argument("--dir", default=".", help="Root directory to scan")
    args = parser.parse_args()
    generate_map(args.dir)
    print(f"✅ REPO_MAP.md generated in {args.dir}")
