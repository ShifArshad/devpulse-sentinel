import sys
import os
from devpulse.analyzer import ASTCodeAnalyzer


def run_cli():
    """Runs the DevPulse Sentinel CLI tool to scan Python files."""
    if len(sys.argv) < 2:
        print("Usage: python -m devpulse.cli <file_or_directory_path>")
        sys.exit(1)

    target_path = sys.argv[1]

    if not os.path.exists(target_path):
        print(f"Error: Path '{target_path}' does not exist.")
        sys.exit(1)

    files_to_scan = []

    if os.path.isfile(target_path):
        files_to_scan.append(target_path)
    elif os.path.isdir(target_path):
        for root, _, files in os.walk(target_path):
            for file in files:
                if file.endswith(".py"):
                    files_to_scan.append(os.path.join(root, file))

    print(f"\n🔍 DevPulse Sentinel: Scanning {len(files_to_scan)} file(s)...\n")

    total_issues = 0

    for file_path in files_to_scan:
        analyzer = ASTCodeAnalyzer(file_path)
        issues = analyzer.analyze()

        if issues:
            print(f"📄 {file_path}:")
            for issue in issues:
                total_issues += 1
                print(f"  ❌ [Line {issue['line_number']}] {issue['issue_type']}: {issue['message']}")
            print()

    if total_issues == 0:
        print("✅ No issues found! Your codebase is healthy.")
    else:
        print(f"⚠️ Total issues found across codebase: {total_issues}")


if __name__ == "__main__":
    run_cli()