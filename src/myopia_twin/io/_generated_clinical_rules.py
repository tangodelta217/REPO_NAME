from __future__ import annotations

# Generated from docs/clinical/CLINICAL_RULE_MANIFEST_v1.json. Do not edit by hand.

CLINICAL_RULE_MANIFEST_ID = 'clinical-rule-manifest-v1'
CLINICAL_RULE_MANIFEST_VERSION = '1.0.0'
CLINICAL_RULE_MANIFEST_PATH = 'docs/clinical/CLINICAL_RULE_MANIFEST_v1.json'
SOURCE_DOCS = ('docs/clinical/CLINICAL_PROTOCOL_v1.md', 'docs/clinical/PILOT_MEASUREMENT_PROTOCOL_v1.md', 'docs/clinical/DEVICE_HARMONIZATION_SOP_v1.md', 'docs/clinical/ORTHO_K_WASHOUT_AND_STABILIZATION_RULE_v1.md', 'docs/clinical/PILOT_CRF_v1.md')
REFRACTION_CLASSES = ('canonical', 'noncanonical')
CYCLOPLEGIA_STATUSES = ('complete', 'partial', 'none', 'unknown')
CANONICAL_DEVIATION_REASONS = ('no_cycloplegia', 'partial_cycloplegia', 'post_ortho_k_without_washout', 'mixed_device_session', 'software_changed_since_previous_visit', 'time_of_day_missing', 'measurement_order_missing', 'operator_missing', 'protocol_deviation', 'unknown')
DEVICE_ROLES = ('axial_length', 'refraction', 'keratometry')
HARMONIZATION_STATUSES = ('canonical_same_stack', 'harmonized_cross_stack', 'mixed_unharmonized', 'unknown')
ORTHO_K_WASHOUT_STATUSES = ('not_applicable', 'complete', 'incomplete', 'unknown')
ORTHO_K_OPTICAL_CONTAMINATION_STATUSES = ('none', 'possible', 'present', 'unknown')
REQUIRED_DEVICE_METADATA_FIELDS = ('device_role', 'manufacturer', 'model', 'software_version', 'site_device_id', 'operator_code', 'measurement_order', 'time_of_day_local', 'harmonization_status')
DEVICE_ROLE_COVERAGE_FLAGS = ('refraction_device_role_missing', 'axial_length_device_role_missing', 'keratometry_device_role_missing')
DERIVED_QUALITY_FLAGS = ('canonical_refraction', 'noncanonical_refraction', 'device_metadata_recorded', 'software_version_recorded', 'measurement_order_recorded', 'time_of_day_recorded', 'adherence_source_recorded', 'operator_recorded', 'mixed_device_session', 'software_changed_since_previous_visit', 'device_harmonization_required', 'ortho_k_optical_contamination', 'washout_incomplete', 'native_eye_not_recovered', 'missing_axial_length', 'missing_keratometry', 'partial_eye_coverage', 'cycloplegia_incomplete', 'refraction_device_role_missing', 'axial_length_device_role_missing', 'keratometry_device_role_missing')
QUALITY_FLAGS_BLOCKING = frozenset({'noncanonical_refraction', 'ortho_k_optical_contamination', 'washout_incomplete', 'native_eye_not_recovered', 'missing_axial_length', 'cycloplegia_incomplete', 'refraction_device_role_missing', 'axial_length_device_role_missing', 'keratometry_device_role_missing'})
QUALITY_FLAGS_NONBLOCKING = frozenset({'mixed_device_session', 'software_changed_since_previous_visit', 'device_harmonization_required', 'missing_keratometry', 'partial_eye_coverage'})
