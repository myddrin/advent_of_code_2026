
tests:
	uv run pytest . -W error

fast-tests:
	uv run pytest . -m 'not slow' -W error

format:
	prek run -a
