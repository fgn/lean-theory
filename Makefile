PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE := 1
export ELAN_TOOLCHAIN := leanprover/lean4:v4.36.0
# A host may set HOME to a workspace while putting the real elan proxy on PATH.
# Prefer the explicit ELAN_HOME. Only use an existing matching toolchain.
ELAN_PROXY := $(shell command -v elan 2>/dev/null)
ELAN_ROOT := $(if $(ELAN_HOME),$(ELAN_HOME),$(abspath $(dir $(ELAN_PROXY))/..))
PINNED_BIN := $(ELAN_ROOT)/toolchains/leanprover--lean4---v4.36.0/bin
ifneq ("$(wildcard $(PINNED_BIN)/lean)","")
export PATH := $(PINNED_BIN):$(PATH)
endif

.PHONY: check test evidence lean verify package

check: test evidence

test:
	$(PYTHON) -m unittest discover -s tests -q

evidence:
	$(PYTHON) -m testbed.model
	$(PYTHON) scripts/check_artifacts.py
	$(PYTHON) scripts/replay_interval.py
	$(PYTHON) experiments/self/cost/replay.py
	$(PYTHON) experiments/self/observations/replay.py

lean:
	$(PYTHON) scripts/verify_lean.py --fresh
	sh experiments/self/cost/check.sh
	sh experiments/self/observations/check.sh
	sh experiments/questions/online/check.sh

verify: check lean

package:
	$(PYTHON) scripts/package.py
