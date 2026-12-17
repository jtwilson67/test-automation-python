import pytest
from coverage import Coverage
from pathlib import Path

class ResultCollector:
    def __init__(self):
        self.results = []
    def pytest_runtest_logreport(self, report):
        if report.when == "call":
            self.results.append({
                "nodeid": report.nodeid,
                "outcome": report.outcome,  # passed/failed/skipped
                "longrepr": str(report.longrepr) if report.failed else None,
                "duration": report.duration,
            })

def run_tests_and_coverage(test_dir: Path, source_dir: Path) -> tuple[list, dict]:
    collector = ResultCollector()
    cov = Coverage(source=[str(source_dir)])
    
    cov.start()
    pytest.main(["-p", "no:terminal", str(test_dir), "-q"], plugins=[collector])
    cov.stop()
    
    # Get coverage summary per file
    data = cov.get_data()
    coverage_info = {}
    for filename in data.measured_files():
        analysis = cov.analysis2(filename)
        coverage_info[filename] = {
            "statements": len(analysis[1]),
            "missing": len(analysis[3]),
            "percent": round((1 - len(analysis[3]) / max(len(analysis[1]), 1)) * 100, 1),
        }
    
    return collector.results, coverage_info