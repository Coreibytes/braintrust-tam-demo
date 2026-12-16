"""Braintrust integration for the Northlight support agent (portfolio demo).

The agent itself lives in Coreibytes/support-agent-evals, a separate, vendor-neutral repo.
This repo adds everything that needs the Braintrust SDK: the eval definition, scorers,
trace export, dataset sync, the CI gate, production-logging helpers and the visual
walkthrough. The agent is used as an engine, checked out at a pinned commit (see ENGINE_REF).
"""
import os
import sys
from pathlib import Path

PROJECT = "northlight-support-agent"
ROOT = Path(__file__).resolve().parent.parent
ENGINE = Path(os.environ.get("ENGINE_DIR", ROOT / "engine"))
ENGINE_REPO = "https://github.com/Coreibytes/support-agent-evals.git"
ENGINE_REF = "c31b0f5f70a5523110ec7fd4b6611f18f5593053"

if not (ENGINE / "support_agent").is_dir():
    raise ImportError(f"agent engine not found at {ENGINE}. Run `make engine` (clones {ENGINE_REPO} at {ENGINE_REF[:7]}).")
if str(ENGINE) not in sys.path:
    sys.path.insert(0, str(ENGINE))
