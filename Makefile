# Standard-library Python; no install step. `make test` is the proof.
PYTHON ?= python3
.PHONY: demo test before after

demo:    ## run each attack on the app before and after the fixes
	$(PYTHON) demo.py

test:    ## run every exploit against before/after and the customer-still-works checks
	$(PYTHON) -W error::ResourceWarning -m unittest discover -s tests -v

before:  ## run the vulnerable app on http://127.0.0.1:8000 (local only)
	$(PYTHON) before.py

after:   ## run the fixed app on http://127.0.0.1:8001 (local only)
	$(PYTHON) after.py
