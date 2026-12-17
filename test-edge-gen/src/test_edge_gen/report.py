def build_report(test_results: list, coverage_info: dict, ast_info: dict) -> dict:
    failures = [r for r in test_results if r["outcome"] == "failed"]
    
    low_coverage = [
        {"file": f, "percent": c["percent"]} 
        for f, c in coverage_info.items() 
        if c["percent"] < 80
    ]
    
    return {
        "summary": {
            "total_tests": len(test_results),
            "passed": sum(1 for r in test_results if r["outcome"] == "passed"),
            "failed": len(failures),
        },
        "failures": failures,
        "low_coverage_files": low_coverage,
        "coverage": coverage_info,
    }