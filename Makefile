.DEFAULT_GOAL := help
PYTHON ?= python3
JS_RUNTIME ?= node
PYTHONPATH := src

.PHONY: help build verify check-media-provenance check-triad-sync qa-visual serve preview preview-drafts preview-vault new-post clean-build

help:
	@echo "Targets:"
	@echo "  make build                     Build public site into build/_site/"
	@echo "  make verify                    Build public + fixture previews and run Python, JS, and media checks"
	@echo "  make check-media-provenance    Run zero-LLM SVG/PNG/figcaption/Feed/manifest hygiene checks"
	@echo "  make qa-visual                 Run headless Chrome CDP desktop/mobile layout & overflow checks"
	@echo "  make serve                     Preview build/_site/ at http://localhost:8000"
	@echo "  make preview PORT=8001         Bind a local-only worktree preview server (public pages)"
	@echo "  make preview-drafts PORT=8001  Bind a local-only preview server including hidden feed drafts"
	@echo "  make preview-vault PORT=8001   Local-only unified preview including quarantined vault entries"
	@echo "  make new-post SLUG=...         Scaffold a new Feed Markdown post"
	@echo "  make clean-build               Remove ephemeral build/ and cache directories"

build:
	@PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" -m web_engine.app.cli --out-dir build/_site

check-media-provenance:
	@PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" scripts/check_media_provenance.py

check-triad-sync:
	@PYTHONDONTWRITEBYTECODE=1 "$(PYTHON)" scripts/check_triad_sync.py

qa-visual:
	@PYTHONDONTWRITEBYTECODE=1 "$(PYTHON)" scripts/qa_visual_cdp.py --site-dir build/_site --pwa-e2e

verify:
	@PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" -m web_engine.app.cli --out-dir build/_site --verify-fixtures
	@PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" scripts/check_media_provenance.py
	@PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" -m unittest discover -s test -p "test_*.py" -v
	@$(JS_RUNTIME) --test test/js/*.test.mjs

serve: build
	@echo "Serving http://localhost:8000 (Ctrl+C to stop)"
	@"$(PYTHON)" -m http.server 8000 --directory build/_site

new-post:
	@test -n "$(SLUG)" || (echo "Usage: make new-post SLUG=my-topic [KIND=note]" && exit 1)
	@PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" -m web_engine.app.cli --new-post "$(SLUG)" --kind "$(or $(KIND),note)"

clean-build:
	@rm -rf build .pytest_cache .mypy_cache .ruff_cache
	@find . -type d -name "__pycache__" -exec rm -rf {} +

PORT ?= 8001
VAULT_DIR ?= ../website-embargo-vault

preview: build
	@echo "Local preview at http://127.0.0.1:$(PORT)/notes/feed/kitaev-mf.html (Ctrl+C to stop)"
	@"$(PYTHON)" -m http.server "$(PORT)" --bind 127.0.0.1 --directory build/_site

preview-drafts:
	@PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" -m web_engine.app.cli --out-dir build/_site --verify-fixtures
	@echo "Local DRAFTS preview (all hidden feed notes) at http://127.0.0.1:$(PORT)/notes/index.html (Ctrl+C to stop)"
	@"$(PYTHON)" -m http.server "$(PORT)" --bind 127.0.0.1 --directory build/fixtures_site

preview-vault:
	@PYTHONPATH=$(PYTHONPATH) "$(PYTHON)" -m web_engine.app.cli --out-dir build/_preview_vault --vault-dir "$(VAULT_DIR)" --include-embargoed-preview
	@echo "Local PRIVATE VAULT preview at http://127.0.0.1:$(PORT)/notes/index.html (Ctrl+C to stop)"
	@"$(PYTHON)" -m http.server "$(PORT)" --bind 127.0.0.1 --directory build/_preview_vault
