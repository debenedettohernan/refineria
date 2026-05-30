.PHONY: test smoke

test:
	python -m pytest -v

smoke:
	python -m pytest tests/smoke/test_repo_layout.py -v
