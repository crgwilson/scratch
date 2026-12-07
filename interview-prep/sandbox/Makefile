PYTHON ?= python3
VENV ?= .venv
BIN := $(VENV)/bin
PYTEST := $(BIN)/python -m pytest
.DEFAULT_GOAL := help

grind75_file = g??_lc????_$(subst -,_,$1).py

.PHONY: venv test test-grind75 test-data-structures test-asyncio-drills test-bst test-cloud-sync test-doubly-linked-list test-extended-lru-cache test-ip-address-iterator test-job-scheduler test-max-heap test-mini-sql test-rate-limiter test-refactoring-drill test-resumable-iterator test-singly-linked-list test-stdlib-drills test-time-kv reset reset-grind75 reset-data-structures clean help

venv: ## Bootstrap your venv
	@if [ ! -x "$(BIN)/python" ]; then $(PYTHON) -m venv "$(VENV)"; fi
	@$(BIN)/python -c 'import pytest' 2>/dev/null || $(BIN)/python -m pip install -e ".[test]"

test: venv ## Run pytest
	$(PYTEST)

test-grind75: venv ## Run all Grind 75 tests
	$(PYTEST) tests/grind75

test-grind75-%: venv ## Run one Grind 75 problem (for example: test-grind75-two-sum)
	$(PYTEST) tests/grind75/*/test_$(call grind75_file,$*)

test-data-structures: venv ## Run all data structure drills
	$(PYTEST) tests/data_structures

test-data-structures-%: venv ## Run one drill (for example: test-data-structures-hash-map)
	$(PYTEST) tests/data_structures/test_$(subst -,_,$*).py

test-singly-linked-list: venv ## Run singly linked list tests
	$(PYTEST) tests/test_singly_linked_list.py

test-doubly-linked-list: venv ## Run doubly linked list tests
	$(PYTEST) tests/test_doubly_linked_list.py

test-max-heap: venv ## Run max heap tests
	$(PYTEST) tests/test_max_heap.py

test-bst: venv ## Run binary search tree tests
	$(PYTEST) tests/test_binary_search_tree.py

test-time-kv: venv ## Run time-based key/value store tests
	$(PYTEST) tests/test_time_based_kv_store.py

test-resumable-iterator: venv ## Run resumable iterator tests
	$(PYTEST) tests/test_resumable_iterator.py

test-rate-limiter: venv ## Run rate limiter tests
	$(PYTEST) tests/test_rate_limiter.py

test-extended-lru-cache: venv ## Run extended LRU cache tests
	$(PYTEST) tests/test_extended_lru_cache.py

test-mini-sql: venv ## Run mini SQL tests
	$(PYTEST) tests/test_mini_sql.py

test-cloud-sync: venv ## Run cloud sync tests
	$(PYTEST) tests/test_cloud_sync.py

test-job-scheduler: venv ## Run job scheduler tests
	$(PYTEST) tests/test_job_scheduler.py

test-ip-address-iterator: venv ## Run IP address iterator tests
	$(PYTEST) tests/test_ip_address_iterator.py

test-refactoring-drill: venv ## Run refactoring drill characterization tests
	$(PYTEST) tests/test_refactoring_drill.py

test-stdlib-drills: venv ## Run standard-library drills
	$(PYTEST) tests/test_stdlib_drills.py

test-asyncio-drills: venv ## Run asyncio drills
	$(PYTEST) tests/test_asyncio_drills.py

clean: ## Cleanup cache files such as pycache, pyc, etc
	find . -type d \( -name "__pycache__" -o -name ".pytest_cache" \) -prune -exec rm -rf {} +
	find . -type f \( -name "*.pyc" -o -name "*.pyo" \) -delete

reset: reset-grind75 reset-data-structures ## Restore all exercise stubs and legacy test templates
	cp reset_templates/src/*.py src/
	cp reset_templates/tests/*.py tests/

reset-grind75: ## Restore all Grind 75 stubs
	@set -e; for difficulty in easy medium hard; do \
		cp reset_templates/src/grind75/$$difficulty/*.py src/grind75/$$difficulty/; \
	done

reset-grind75-%: ## Restore one Grind 75 stub (for example: reset-grind75-two-sum)
	@set -- reset_templates/src/grind75/*/$(call grind75_file,$*); \
	cp "$$1" "$${1#reset_templates/}"

reset-data-structures: ## Restore all data structure stubs
	cp reset_templates/src/data_structures/*.py src/data_structures/

reset-data-structures-%: ## Restore one drill (for example: reset-data-structures-hash-map)
	cp reset_templates/src/data_structures/$(subst -,_,$*).py src/data_structures/$(subst -,_,$*).py

reset-%: ## Reset one exercise's source and test (for example: reset-stdlib-drills)
	test -f reset_templates/src/$(subst -,_,$*).py
	test -f reset_templates/tests/test_$(subst -,_,$*).py
	cp reset_templates/src/$(subst -,_,$*).py src/$(subst -,_,$*).py
	cp reset_templates/tests/test_$(subst -,_,$*).py tests/test_$(subst -,_,$*).py

help: ## Prints help for targets with comments
	@cat $(MAKEFILE_LIST) | grep -E '^[a-zA-Z0-9_%-]+:.*?## .*$$' | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'
