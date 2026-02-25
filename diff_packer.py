import subprocess
import os

def get_changed_files():
    """Identifies modified files in the current branch vs main."""
    try:
        cmd = ["git", "diff", "--name-only", "main...HEAD"]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return [f.strip() for f in result.stdout.split('\n') if f.strip()]
    except subprocess.CalledProcessError:
        print("⚠️ Git diff failed. Ensure you are in a git repo and 'main' exists.")
        return []

def bundle_context(files, output="ACTIVE_CONTEXT.md"):
    if not files:
        print("No changes detected.")
        return

    with open(output, "w") as bundle:
        bundle.write("# Changed Files Context\n\n")
        for file in files:
            if os.path.exists(file) and os.path.isfile(file):
                with open(file, 'r', errors='ignore') as f:
                    bundle.write(f"## {file}\n```\n{f.read()}\n```\n\n")
    print(f"✅ Packed {len(files)} files into {output}")

if __name__ == "__main__":
    changed = get_changed_files()
    bundle_context(changed)
