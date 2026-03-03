install: 
	uv sync
VD-games:
	uv run VD-games
build:
	uv build
packet-install:
	uv tool install dist/*.whl
Lint: 
	uv run ruff check Vd_games
