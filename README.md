# DevPulse Sentinel 🛡️

**DevPulse Sentinel** is a lightweight, AST-based CLI code health tool built in Python. It automatically scans Python codebases to detect code smells, missing documentation, and unhandled exception blocks before code reaches production.

---

## 🚀 Features

- **AST Parsing**: Scans Python source code using Python's native `ast` module without executing untrusted code.
- **Docstring Validation**: Identifies missing docstrings across functions and methods.
- **Exception Handler Checks**: Flags dangerous bare `except:` clauses and broad `except Exception:` catches.
- **Syntax Error Protection**: Gracefully catches syntax errors across multi-file scans without crashing.
- **Command-Line Interface**: Run code audits easily on individual files or entire directory trees.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/ShifArshad/devpulse-sentinel.git](https://github.com/ShifArshad/devpulse-sentinel.git)
   cd devpulse-sentinel