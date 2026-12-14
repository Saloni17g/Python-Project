# Python Project

A collection of Python learning projects and experiments.

## Project structure

```text
Python-Project/
├── pythonProject/       # Python project workspace
├── .gitignore
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Saloni17g/Python-Project.git
cd Python-Project/pythonProject
```

### 2. Create and activate a virtual environment

On Windows (Command Prompt):

```bat
py -m venv venv
venv\Scripts\activate
```

On Windows (PowerShell):

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

If a `requirements.txt` file is present:

```bash
python -m pip install -r requirements.txt
```

When adding or changing dependencies in your local environment, regenerate the file:

```bash
python -m pip freeze > requirements.txt
```

Commit `requirements.txt` so other developers can recreate the environment. Do not commit the virtual environment itself.

## Why the `venv` folder is not in Git

The virtual environment contains locally installed packages, interpreter files, and machine-specific paths. It is intentionally excluded by `.gitignore`. Anyone cloning this repository should create their own environment and install the project's dependencies.

## Current repository contents

The repository currently contains the `pythonProject/.idea` PyCharm project metadata. Python source files and a `requirements.txt` are not present in the GitHub branch yet. Add your actual `.py` files and generate `requirements.txt` from your local environment before expecting the project to run after cloning.
