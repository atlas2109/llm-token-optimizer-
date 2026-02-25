
# LLM Token Optimizer Tools

A collection of lightweight Python utilities designed to reduce token usage when working with LLMs like Claude Code, Cursor, or ChatGPT.

## Tools

1.  **`repomap.py`**: Generates a structural "skeleton" of your Python project. It includes class and function signatures but removes the logic, allowing the LLM to understand your codebase's architecture without consuming massive amounts of context.
2.  **`diff_packer.py`**: Extracts only the code you've modified in your current git branch compared to `main`. This allows for highly focused debugging and feature implementation.

## Usage

### Generate Repository Map
```bash
python repomap.py

##pack active changes
python diff_packer.py
