# todify

A minimal, zero‑dependency command‑line todo list manager.

## Features
- Add, list, complete, and delete tasks
- Persist tasks in `~/.todify.json`
- Fully typed Python 3.9+ code
- MIT‑licensed, ready to fork or use as a template

## Installation
```bash
# Clone the repo
git clone https://github.com/your‑username/todify.git
cd todify

# Install (editable mode) – optional but handy for development
pip install -e .
```

Or simply copy the single `todify.py` script to a location on your `$PATH` and run it with Python.

## Usage
```bash
# Add a new task
todify add "Buy groceries"

# List all tasks
todify list

# Mark a task as done (by its ID)
todify done 2

# Remove a task permanently
todify remove 3
```

## Development
- Run the test suite: `python -m unittest discover tests`
- Lint with `ruff .` (or any linter of your choice)

## Contributing
Feel free to open issues or submit pull requests. Follow the standard GitHub workflow:
1. Fork the repo
2. Create a branch (`git checkout -b feat/awesome-feature`)
3. Commit with a conventional message (`git commit -m "feat: add awesome feature"`)
4. Push and open a PR

## License
MIT – see the `LICENSE` file.
