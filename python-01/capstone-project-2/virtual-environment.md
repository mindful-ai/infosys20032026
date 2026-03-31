
Python's venv module creates isolated virtual environments, allowing you to manage separate package versions for different projects, avoiding conflicts and keeping the system environment clean. 

Create an environment using python -m venv <env_name>, activate it with source <env_name>/bin/activate (Linux/macOS) or <env_name>\Scripts\activate (Windows). 

Key Aspects of venv:

Isolation: Each environment has its own Python interpreter and site-packages, preventing dependency clashes.

Built-in: venv is included with Python 3, requiring no external installation.

Storage: Common practice is to create a .venv directory within the project folder.

Workflow: After activation, pip installs packages directly into that specific environment. 

Create: python -m venv .venv
Activate (Windows): .venv\Scripts\activate
Activate (macOS/Linux): source .venv/bin/activate
Deactivate: Run the command deactivate in the terminal