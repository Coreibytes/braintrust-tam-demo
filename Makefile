ENGINE_REF := c31b0f5f70a5523110ec7fd4b6611f18f5593053
.PHONY: engine eval gate site test lint check dataset baseline
engine:   ; test -d engine/.git || git clone https://github.com/Coreibytes/support-agent-evals.git engine; git -C engine fetch -q origin && git -C engine checkout -q $(ENGINE_REF)
lint:     ; ruff check .
test:     ; pytest -q
eval:     ; python -m braintrust_demo.run
dataset:  ; python -m braintrust_demo.sync_dataset --dry-run
baseline: ; python -m braintrust_demo.run --write-baseline
site:     ; python -m braintrust_demo.site_data
check: lint test eval site ; git diff --exit-code site/data.js
