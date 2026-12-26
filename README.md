# myproject

Description

## Software Requirements

- Python (`>= 3.10`)
- `pip` Python module
- `venv` Python module
- *(Optional)* `gettext` tools (`xgettext`, `msgfmt`) and [Poedit](https://poedit.net) for localization

## Quick Start (Using This Template)

1. **Clone the repository and helper scripts**:
   ```bash
   git clone git@github.com:willygroup/scripts.git
   ```
2. **Initialize the project name** (replaces `myproject` and `my-app` across folders, imports, `.spec`, `.ifp`, and `pyproject.toml`):
   ```bash
   # Preview changes without modifying files
   python scripts/init_project.py your_package_name --dry-run

   # Apply the new name
   python scripts/init_project.py your_package_name
   ```
   *(Run `python scripts/init_project.py --help` for full usage details.)*

## Python Environment

### Linux

#### Create the Python environment
```bash
source ./scripts/create_python_venv_linux.sh
```

#### Activate the Python environment
```bash
source .linux_env/bin/activate
```
or
```bash
source scripts/activate_linux_venv.sh
```

#### Install the package in editable mode
```bash
pip install -e ".[dev]"
```

#### Run the program
After activating the Python environment:
```bash
python -m myproject
```

#### Deactivate the Python environment
```bash
deactivate
```

### Windows PowerShell

#### Create the Python environment
```powershell
.\scripts\create_python_venv_win.ps1
```

#### Activate the Python environment
```powershell
.\scripts\activate_win_venv.ps1
```

#### Install the package in editable mode
```powershell
pip install -e ".[dev]"
```

#### Run the program
After activating the Python environment:
```powershell
python -m myproject
```

#### Deactivate the Python environment
```powershell
deactivate
```

## Development & Quality Checks

All linter, formatter, and coverage rules are configured in `pyproject.toml` and automatically verified via GitHub Actions.

- **Linting & Formatting (Ruff)**:
  ```bash
  ruff check .
  ruff format --check .
  ```
- **Static Analysis (Pylint)**:
  ```bash
  pylint src scripts
  ```
- **Unit Tests & Code Coverage**:
  ```bash
  coverage run -m unittest discover -v -s "tests/" -p "*_test.py"
  coverage report
  ```

## Create a Windows Executable & Installer

1. Review `my-app.spec` (ensure the entry point points to `src/myproject/__main__.py` and the app name is updated).
2. Launch the PyInstaller build script to generate the executable:
   ```powershell
   .\scripts\create_exe.ps1
   ```
3. Once `dist/<appname>/<appname>.exe` is created and tested, build the installer with InstallForge:
   ```powershell
   .\scripts\compile_installforge.py
   ```

## How to Use `myproject`

### Start the application with a different language on Linux
```bash
LANG=it_IT.UTF-8 python -m myproject
LANG=en_US.UTF-8 python -m myproject
```

### Translate Your Application

#### Option 1: Create and update `.po` files with a script
Run `create_translation_files.ps1` to automatically create or update `.po` files, then use [Poedit](https://poedit.net) to translate strings and compile `.mo` files.

#### Option 2: Manual translation workflow

1. **Extract translatable strings into a `.po` file**:
   ```bash
   xgettext \$(git ls-files '*.py')
   ```
   This creates a `messages.po` file in the root directory. Copy it into the target language folder `files/locale/<LANG>/LC_MESSAGES/`.
2. **Translate strings**:
   Open `files/locale/<LANG>/LC_MESSAGES/messages.po` with [Poedit](https://poedit.net) and add your translations.
3. **Compile `.po` into `.mo`**:
   ```bash
   msgfmt files/locale/<LANG>/LC_MESSAGES/messages.po -o files/locale/<LANG>/LC_MESSAGES/messages.mo
   ```
   Example for Italian:
   ```bash
   msgfmt files/locale/it_IT/LC_MESSAGES/messages.po -o files/locale/it_IT/LC_MESSAGES/messages.mo
   ```
