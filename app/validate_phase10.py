
"""
Healthcare-AI-RAG
Phase 10 - Stage 2
Step 16: Project preflight validation

This script does not call Azure APIs
or display environment variable values.
"""

import ast
import importlib.metadata
import json
import subprocess
import sys
from pathlib import Path
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]

results = []


def report(status, name, details=""):
    results.append((status, name))

    print(f"[{status}] {name}")

    if details:
        print(f"       {details}")


def check_python():
    print("\n--- Python Environment ---")

    report("PASS", "Python version", sys.version.split()[0])

    report("INFO", "Python executable", sys.executable)

    if sys.prefix != sys.base_prefix:
        report("PASS", "Virtual environment active")
    else:
        report("WARN", "Virtual environment not detected")


def check_packages():
    print("\n--- Python Dependencies ---")

    packages = [
        "langgraph",
        "langchain-core",
        "openai",
        "azure-search-documents",
        "faiss-cpu",
        "fastapi",
        "streamlit",
        "python-dotenv",
    ]

    for package in packages:
        try:
            version = importlib.metadata.version(package)

            report("PASS", package, version)

        except importlib.metadata.PackageNotFoundError:
            report("WARN", package, "Package not detected")


def check_files():
    print("\n--- Existing Project Files ---")

    required_files = [
        "app/agentic/__init__.py",
        "app/agentic/state.py",
        "app/agentic/nodes.py",
        "app/agentic/graph.py",
        "app/test_langgraph.py",
        ".gitignore",
        "README.md",
    ]

    for filename in required_files:
        path = ROOT / filename

        if path.is_file():
            report("PASS", filename)
        else:
            report("FAIL", filename, "File not found")

    if (ROOT / ".env").is_file():
        report("PASS", "Local .env exists")
    else:
        report("WARN", "Local .env not found")


def check_syntax():
    print("\n--- LangGraph Python Syntax ---")

    agentic_dir = ROOT / "app" / "agentic"

    if not agentic_dir.is_dir():
        report("FAIL", "Agentic directory missing")
        return

    for path in sorted(agentic_dir.rglob("*.py")):
        try:
            source = path.read_text(encoding="utf-8-sig")

            ast.parse(source, filename=str(path))

            report("PASS", str(path.relative_to(ROOT)))

        except (SyntaxError, UnicodeError, OSError) as exc:
            report(
                "FAIL",
                str(path.relative_to(ROOT)),
                type(exc).__name__,
            )


def run_git(*args):
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=15,
    )


def check_git_security():
    print("\n--- Git Security ---")

    try:
        repo = run_git("rev-parse", "--is-inside-work-tree")

        if repo.returncode != 0:
            report("FAIL", "Git repository not detected")
            return

        report("PASS", "Git repository detected")

        ignored = run_git("check-ignore", "-q", ".env")

        if ignored.returncode == 0:
            report("PASS", ".env is ignored")
        else:
            report("FAIL", ".env ignore rule not confirmed")

        tracked = run_git("ls-files", "--", ".env")

        if tracked.returncode != 0:
            report("FAIL", "Unable to check tracked files")

        elif tracked.stdout.strip():
            report("FAIL", ".env is tracked by Git")

        else:
            report("PASS", ".env is not tracked")

        history = run_git(
            "log",
            "HEAD",
            "--format=%h",
            "--",
            ".env",
        )

        if history.returncode != 0:
            report("FAIL", "Unable to check Git history")

        elif history.stdout.strip():
            report(
                "WARN",
                ".env appears in branch history",
                "Review history before pushing.",
            )

        else:
            report("PASS", "No .env history on current branch")

    except (OSError, subprocess.TimeoutExpired):
        report("FAIL", "Git validation could not run")


def check_ollama():
    print("\n--- Local Ollama Service ---")

    try:
        with urlopen(
            "http://localhost:11434/api/tags",
            timeout=5,
        ) as response:
            data = json.load(response)

        report("PASS", "Ollama service is accessible")

        models = data.get("models", [])

        if not models:
            report("WARN", "No local Ollama models found")

        for model in models:
            report(
                "INFO",
                "Available model",
                model.get("name", "Unknown"),
            )

    except Exception as exc:
        report(
            "WARN",
            "Ollama service unavailable",
            type(exc).__name__,
        )


def print_summary():
    print("\n" + "=" * 55)
    print("PHASE 10 - STAGE 2 PREFLIGHT SUMMARY")
    print("=" * 55)

    passed = sum(s == "PASS" for s, _ in results)
    warnings = sum(s == "WARN" for s, _ in results)
    failed = sum(s == "FAIL" for s, _ in results)

    print(f"Passed   : {passed}")
    print(f"Warnings : {warnings}")
    print(f"Failed   : {failed}")
    print("Azure API calls: 0")

    if failed:
        print("\nSTATUS: Resolve failures before proceeding.")
        return 1

    if warnings:
        print("\nSTATUS: Review warnings before proceeding.")
        return 0

    print("\nSTATUS: Local preflight checks passed.")
    return 0


def main():
    print("=" * 55)
    print("Healthcare-AI-RAG")
    print("Phase 10 - Stage 2 - Step 16")
    print("=" * 55)

    print(f"Project root: {ROOT}")

    check_python()
    check_packages()
    check_files()
    check_syntax()
    check_git_security()
    check_ollama()

    return print_summary()


if __name__ == "__main__":
    sys.exit(main())
