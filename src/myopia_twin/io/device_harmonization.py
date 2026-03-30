from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any, Literal

SupportStatus = Literal["supported", "low_confidence", "blocked"]
PolicyStatus = Literal[
    "same_device_same_software",
    "same_device_software_changed",
    "mixed_device_harmonized",
    "mixed_device_unharmonized",
    "measurement_order_shift",
    "site_protocol_incomplete",
]
Channel = Literal["axial_length", "spherical_equivalent", "keratometry"]

_REPO_ROOT = Path(__file__).resolve().parents[3]
DEVICE_HARMONIZATION_POLICY_PATH = _REPO_ROOT / "data/contracts/device_harmonization_policy_v1.json"


@dataclass(frozen=True)
class DeviceHarmonizationStatusRule:
    status_id: PolicyStatus
    description: str
    overall_support_status: SupportStatus
    modality_support: dict[Channel, SupportStatus]
    blocked_claims: tuple[str, ...]
    requires_harmonization_review: bool
    requires_site_protocol_follow_up: bool
    canonical_for_fit_modalities: tuple[Channel, ...]
    reason_codes: tuple[str, ...]

    def support_for(self, channel: Channel) -> SupportStatus:
        return self.modality_support[channel]


@dataclass(frozen=True)
class DeviceHarmonizationPolicyManifest:
    contract_version: str
    evaluated_on: str
    last_verified_by_prompt: str
    scope: str
    source_documents: tuple[str, ...]
    required_device_metadata_fields: tuple[str, ...]
    canonical_measurement_sequence: dict[str, int]
    numeric_correction_allowed: bool
    status_precedence: tuple[PolicyStatus, ...]
    statuses: dict[PolicyStatus, DeviceHarmonizationStatusRule]

    def rule_for(self, status_id: PolicyStatus) -> DeviceHarmonizationStatusRule:
        return self.statuses[status_id]


@dataclass(frozen=True)
class DeviceHarmonizationDecision:
    policy_status: PolicyStatus
    overall_support_status: SupportStatus
    modality_support: dict[Channel, SupportStatus]
    blocked_claims: tuple[str, ...]
    reason_codes: tuple[str, ...]
    mixed_device_session: bool
    software_changed_since_previous_visit: bool
    measurement_order_shift: bool
    site_protocol_complete: bool
    numeric_correction_allowed: bool
    requires_harmonization_review: bool
    requires_site_protocol_follow_up: bool

    def support_for(self, channel: Channel) -> SupportStatus:
        return self.modality_support[channel]


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _text(value: object) -> str | None:
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def _value(item: object, key: str) -> object:
    if isinstance(item, dict):
        return item.get(key)
    return getattr(item, key, None)


def _device_role(item: object) -> str | None:
    return _text(_value(item, "device_role"))


def _measurement_order_shift(
    devices: tuple[object, ...],
    canonical_measurement_sequence: dict[str, int],
) -> bool:
    present_roles = {
        role
        for role in (_device_role(item) for item in devices)
        if role in canonical_measurement_sequence
    }
    if len(present_roles) < 2:
        return False
    observed_order = sorted(
        (
            (int(_value(item, "measurement_order")), role)
            for item in devices
            for role in (_device_role(item),)
            if role in present_roles and isinstance(_value(item, "measurement_order"), int)
        ),
        key=lambda item: item[0],
    )
    if len(observed_order) != len(present_roles):
        return False
    observed_roles = [role for _, role in observed_order]
    canonical_roles = sorted(present_roles, key=lambda role: canonical_measurement_sequence[role])
    return observed_roles != canonical_roles


def _site_protocol_incomplete(
    *,
    devices: tuple[object, ...],
    required_fields: tuple[str, ...],
    mixed_device_with_previous_visits: bool,
    software_changed_since_previous_visit: bool,
) -> bool:
    if not devices:
        return True
    roles: list[str] = []
    orders: list[int] = []
    harmonization_statuses: list[str] = []
    for item in devices:
        role = _device_role(item)
        if role is None:
            return True
        roles.append(role)
        for field_name in required_fields:
            value = _value(item, field_name)
            if field_name == "measurement_order":
                if not isinstance(value, int) or value < 1:
                    return True
                orders.append(value)
                continue
            if field_name == "harmonization_status":
                status = _text(value)
                if status is None:
                    return True
                harmonization_statuses.append(status)
                continue
            if _text(value) is None:
                return True
        if _text(_value(item, "harmonization_status")) == "unknown":
            return True
    if len(set(roles)) != len(roles):
        return True
    if len(set(orders)) != len(orders):
        return True
    cross_stack_present = any(
        status in {"harmonized_cross_stack", "mixed_unharmonized"}
        for status in harmonization_statuses
    )
    if mixed_device_with_previous_visits and not cross_stack_present:
        return True
    if not mixed_device_with_previous_visits and cross_stack_present:
        return True
    if software_changed_since_previous_visit and any(
        _text(_value(item, "software_version")) is None for item in devices
    ):
        return True
    return False


def _rule_from_payload(status_id: PolicyStatus, payload: dict[str, Any]) -> DeviceHarmonizationStatusRule:
    modality_support = {
        channel: str(status)  # type: ignore[dict-item]
        for channel, status in dict(payload["modality_support"]).items()
    }
    return DeviceHarmonizationStatusRule(
        status_id=status_id,
        description=str(payload["description"]),
        overall_support_status=str(payload["overall_support_status"]),  # type: ignore[arg-type]
        modality_support=modality_support,
        blocked_claims=tuple(str(value) for value in payload.get("blocked_claims", ())),
        requires_harmonization_review=bool(payload.get("requires_harmonization_review", False)),
        requires_site_protocol_follow_up=bool(payload.get("requires_site_protocol_follow_up", False)),
        canonical_for_fit_modalities=tuple(
            str(value)  # type: ignore[arg-type]
            for value in payload.get("canonical_for_fit_modalities", ())
        ),
        reason_codes=tuple(str(value) for value in payload.get("reason_codes", ())),
    )


def _manifest_from_payload(payload: dict[str, Any]) -> DeviceHarmonizationPolicyManifest:
    statuses_payload = dict(payload["statuses"])
    return DeviceHarmonizationPolicyManifest(
        contract_version=str(payload["contract_version"]),
        evaluated_on=str(payload["evaluated_on"]),
        last_verified_by_prompt=str(payload["last_verified_by_prompt"]),
        scope=str(payload["scope"]),
        source_documents=tuple(str(value) for value in payload.get("source_documents", ())),
        required_device_metadata_fields=tuple(str(value) for value in payload["required_device_metadata_fields"]),
        canonical_measurement_sequence={
            str(item["device_role"]): int(item["expected_order"])
            for item in payload["canonical_measurement_sequence"]
        },
        numeric_correction_allowed=bool(payload["numeric_correction_policy"]["numeric_correction_allowed"]),
        status_precedence=tuple(str(value) for value in payload["status_precedence"]),  # type: ignore[arg-type]
        statuses={
            status_id: _rule_from_payload(status_id, dict(item))  # type: ignore[arg-type]
            for status_id, item in statuses_payload.items()
        },
    )


@lru_cache(maxsize=1)
def load_device_harmonization_policy_json() -> dict[str, Any]:
    return _load_json(DEVICE_HARMONIZATION_POLICY_PATH)


@lru_cache(maxsize=1)
def load_device_harmonization_policy() -> DeviceHarmonizationPolicyManifest:
    return _manifest_from_payload(load_device_harmonization_policy_json())


def get_device_harmonization_status_rule(status_id: PolicyStatus) -> DeviceHarmonizationStatusRule:
    return load_device_harmonization_policy().rule_for(status_id)


def classify_device_harmonization(
    *,
    devices: tuple[object, ...],
    mixed_device_with_previous_visits: bool,
    software_changed_since_previous_visit: bool,
) -> DeviceHarmonizationDecision:
    manifest = load_device_harmonization_policy()
    site_protocol_complete = not _site_protocol_incomplete(
        devices=devices,
        required_fields=manifest.required_device_metadata_fields,
        mixed_device_with_previous_visits=mixed_device_with_previous_visits,
        software_changed_since_previous_visit=software_changed_since_previous_visit,
    )
    measurement_order_shift = (
        site_protocol_complete
        and _measurement_order_shift(devices, manifest.canonical_measurement_sequence)
    )
    harmonization_statuses = {
        _text(_value(item, "harmonization_status"))
        for item in devices
    }
    mixed_unharmonized = "mixed_unharmonized" in harmonization_statuses
    mixed_harmonized = (
        mixed_device_with_previous_visits
        and not mixed_unharmonized
        and "harmonized_cross_stack" in harmonization_statuses
    )

    if not site_protocol_complete:
        policy_status: PolicyStatus = "site_protocol_incomplete"
    elif mixed_unharmonized:
        policy_status = "mixed_device_unharmonized"
    elif mixed_harmonized:
        policy_status = "mixed_device_harmonized"
    elif software_changed_since_previous_visit:
        policy_status = "same_device_software_changed"
    elif measurement_order_shift:
        policy_status = "measurement_order_shift"
    else:
        policy_status = "same_device_same_software"

    rule = manifest.rule_for(policy_status)
    return DeviceHarmonizationDecision(
        policy_status=policy_status,
        overall_support_status=rule.overall_support_status,
        modality_support=dict(rule.modality_support),
        blocked_claims=rule.blocked_claims,
        reason_codes=rule.reason_codes,
        mixed_device_session=bool(mixed_device_with_previous_visits),
        software_changed_since_previous_visit=bool(software_changed_since_previous_visit),
        measurement_order_shift=measurement_order_shift,
        site_protocol_complete=site_protocol_complete,
        numeric_correction_allowed=manifest.numeric_correction_allowed,
        requires_harmonization_review=rule.requires_harmonization_review,
        requires_site_protocol_follow_up=rule.requires_site_protocol_follow_up,
    )
