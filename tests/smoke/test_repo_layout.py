from pathlib import Path


def test_required_paths_exist():
    required = [
        "src/common",
        "src/edge_agent",
        "src/cloud_ingest",
        "src/rules_engine",
        "src/api_platform",
        "src/dashboard_web",
        "tests",
    ]
    for p in required:
        assert Path(p).is_dir(), f"Missing required directory: {p}"
