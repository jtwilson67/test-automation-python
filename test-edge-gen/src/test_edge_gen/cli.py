import argparse
import tempfile
from pathlib import Path
from .ast_scanner import scan_project
from .llm_client import generate_tests
from .test_runner import run_tests_and_coverage
from .report import build_report
import json

def main():
    parser = argparse.ArgumentParser(description="AST + LLM edge-case test generator")
    parser.add_argument("project", type=Path, help="Path to Python project")
    parser.add_argument("--output", type=Path, default=Path("report.json"))
    args = parser.parse_args()
    
    # 1. Scan
    ast_data = scan_project(args.project)
    
    # 2. Generate tests
    with tempfile.TemporaryDirectory() as tmpdir:
        test_dir = Path(tmpdir)
        for filepath, funcs in ast_data.items():
            for func in funcs:
                code = generate_tests(func)
                test_file = test_dir / f"test_{func['name']}.py"
                test_file.write_text(code)
        
        # 3. Run with coverage
        results, coverage = run_tests_and_coverage(test_dir, args.project)
    
    # 4. Report
    report = build_report(results, coverage, ast_data)
    args.output.write_text(json.dumps(report, indent=2))
    print(f"Report written to {args.output}")
    print(f"Tests: {report['summary']['passed']} passed, {report['summary']['failed']} failed")