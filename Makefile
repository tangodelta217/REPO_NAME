PYTHON ?= python
PYTEST ?= pytest
PYTHONPATH_EXPORT = PYTHONPATH=src

.PHONY: test test-v1 test-legacy test-e2e certify-v1 audit-v1-imports smoke-fit smoke-report smoke-paper2 check-release-posture check-release-posture-paper2

test:
	$(PYTHONPATH_EXPORT) $(PYTEST)

test-v1:
	$(PYTHONPATH_EXPORT) $(PYTEST) -m v1

test-legacy:
	$(PYTHONPATH_EXPORT) $(PYTEST) -m legacy

test-e2e:
	$(PYTHONPATH_EXPORT) $(PYTEST) tests/test_e2e_patient_to_fit_report.py tests/test_e2e_patient_to_counterfactual_report.py

certify-v1:
	$(PYTHONPATH_EXPORT) $(PYTEST) tests/test_release_manifest_v1.py
	$(PYTHONPATH_EXPORT) $(PYTEST) tests/test_fit_result_schema.py tests/test_counterfactual_report_schema.py
	$(PYTHONPATH_EXPORT) $(PYTEST) tests/test_patient_schema_validation.py tests/test_patient_loader.py tests/test_regime_classifier.py tests/test_qc_rules.py
	$(PYTHONPATH_EXPORT) $(PYTEST) tests/test_frozen_prior_provenance.py tests/test_paper2_acceptance.py tests/test_paper2_threshold_governance.py
	$(MAKE) test-e2e
	$(MAKE) test-v1

audit-v1-imports:
	$(PYTHONPATH_EXPORT) $(PYTEST) tests/test_no_legacy_imports_in_v1_paths.py

smoke-fit:
	mkdir -p .smoke/fit
	$(PYTHONPATH_EXPORT) $(PYTHON) -m myopia_twin.cli.fit_patient examples/patient_longitudinal_minimal.json --output .smoke/fit/fit_patient.json --coarse-grid-points 5 --refine-grid-points 5

smoke-report:
	mkdir -p .smoke/report
	$(PYTHONPATH_EXPORT) $(PYTHON) -m myopia_twin.cli.report_patient examples/patient_longitudinal_minimal.json --output-dir .smoke/report --coarse-grid-points 5 --refine-grid-points 5 --counterfactual-horizon-months 6

smoke-paper2:
	mkdir -p .smoke/paper2-identifiability .smoke/paper2-counterfactual
	$(PYTHONPATH_EXPORT) $(PYTHON) -m myopia_twin.cli.run_paper2 identifiability --output-dir .smoke/paper2-identifiability --cohort-size 1 --seed 1 --forecast-visits 1 --visit-interval-months 1 --grid-points 3 --horizon-months 3
	$(PYTHONPATH_EXPORT) $(PYTHON) -m myopia_twin.cli.run_paper2 counterfactual --output-dir .smoke/paper2-counterfactual --regime D --observed-visits 3 --treatment-pattern switch --adherence-known --cohort-size 1 --seed 1 --forecast-visits 1 --visit-interval-months 1 --grid-points 3 --horizon-months 3

check-release-posture:
	$(PYTHONPATH_EXPORT) $(PYTHON) -m myopia_twin.cli.check_release_posture

check-release-posture-paper2:
	$(PYTHONPATH_EXPORT) $(PYTHON) -m myopia_twin.cli.check_release_posture --paper2-bundle-dir results/paper2/release_bundle --require-paper2-bundle
