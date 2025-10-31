# UV Migration Guide

## What Changed

Singapore Career Pulse now uses **UV** as the recommended package manager for faster, more reliable dependency management.

## Changes Made

### 1. New Files Added

- **`pyproject.toml`** - Modern Python project configuration with all dependencies
- **`setup.sh`** - Automated setup script for macOS/Linux
- **`setup.ps1`** - Automated setup script for Windows
- **`.gitignore`** - Updated to ignore UV-specific files (`.venv/`, `uv.lock`)

### 2. Documentation Updated

- **`README.md`** - Installation section now features UV as primary method
- **`QUICKSTART.md`** - Updated with UV commands throughout
- All code examples now show UV commands first, pip as alternative

### 3. Backward Compatibility

✅ **Everything still works with pip!**

The original `requirements.txt` is maintained, so you can still use:
```bash
pip install -r requirements.txt
```

## Installation Comparison

### Before (pip only)
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```
⏱️ **Time**: 2-5 minutes

### After (UV - Recommended)
```bash
uv sync
```
⏱️ **Time**: 10-30 seconds

### After (Automated - Easiest)
```bash
./setup.sh  # macOS/Linux
# or
.\setup.ps1  # Windows
```
⏱️ **Time**: 15-45 seconds (includes UV installation if needed)

## Quick Command Reference

### Installation
```bash
# Automated
./setup.sh  # macOS/Linux
.\setup.ps1  # Windows

# Manual with UV
uv sync

# Traditional pip
pip install -r requirements.txt
```

### Running Commands

**With UV (no activation needed):**
```bash
uv run python process_data.py
uv run streamlit run streamlit_app/app.py
uv run jupyter notebook notebooks/01_data_processing_and_eda.ipynb
```

**With activated venv:**
```bash
# Activate first
source .venv/bin/activate  # UV creates .venv/
# or
source venv/bin/activate   # pip creates venv/

# Then run normally
python process_data.py
streamlit run streamlit_app/app.py
```

## Why UV?

### Speed
- **10-100x faster** dependency resolution
- Parallel downloads and installs
- Smart caching

### Simplicity
- One command: `uv sync`
- Automatically creates virtual environment
- No need to activate venv for running commands

### Reliability
- Deterministic installs (lock file)
- Better dependency resolution
- Catches conflicts earlier

### Modern
- Written in Rust (fast and safe)
- Designed for Python package management from scratch
- Actively developed by Astral (Ruff creators)

## For Instructors

### Teaching with UV

**Advantages:**
- Students spend less time on setup, more on learning
- Consistent environments across all students
- Teaches modern Python tooling
- Faster iteration during class

**Example Class Flow:**
```bash
# Start of class (1 minute)
./setup.sh

# During class - no venv activation needed
uv run python process_data.py
uv run streamlit run streamlit_app/app.py

# Students can start coding immediately!
```

### Comparison Demo

Show students both methods:
1. Traditional pip (show it's slower)
2. UV (show the speed difference)
3. Explain why modern tools matter

## Troubleshooting

### UV not found after install
```bash
# Reload shell
source ~/.bashrc  # or ~/.zshrc

# Or use full path
~/.cargo/bin/uv sync
```

### Want to use pip instead?
```bash
# That's fine! Just use:
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Everything will work the same
```

### Lock file issues
```bash
# If uv.lock has conflicts
rm uv.lock
uv sync
```

## Migration for Existing Projects

If you already have the project set up with pip:

### Option 1: Keep using pip
No changes needed! Continue using your existing setup.

### Option 2: Switch to UV
```bash
# 1. Deactivate current venv
deactivate

# 2. Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Sync with UV
uv sync

# 4. Activate new venv
source .venv/bin/activate

# Done! Now using UV
```

## Additional Resources

- [UV Documentation](https://docs.astral.sh/uv/)
- [UV GitHub](https://github.com/astral-sh/uv)
- [Why UV is Fast](https://astral.sh/blog/uv)
- [UV vs pip comparison](https://docs.astral.sh/uv/pip/compatibility/)

## Summary

✅ **UV is now the recommended way to set up this project**
✅ **Automated setup scripts make it even easier**
✅ **Backward compatible - pip still works**
✅ **10-100x faster than pip**
✅ **Better for teaching - students spend less time on setup**

---

**Updated**: October 31, 2025
**Migration Status**: ✅ Complete
