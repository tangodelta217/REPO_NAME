from __future__ import annotations

from typing import Any, Callable, Mapping

from myopia_twin.governance import multimodal_raw_translator_authorized
from myopia_twin.multimodal.raw_translators import (
    ResearchOnlyTranslatorOutput,
    translate_summarized_choroid_sidecar,
    translate_summarized_posterior_contour_sidecar,
)

TranslatorCallable = Callable[[Mapping[str, Any]], ResearchOnlyTranslatorOutput]

_TRANSLATOR_REGISTRY: dict[str, TranslatorCallable] = {
    "summarized_choroid_oct_v1": translate_summarized_choroid_sidecar,
    "summarized_posterior_contour_v1": translate_summarized_posterior_contour_sidecar,
}


def available_multimodal_raw_translators() -> tuple[str, ...]:
    return tuple(sorted(_TRANSLATOR_REGISTRY))


def get_multimodal_raw_translator(translator_id: str) -> TranslatorCallable:
    try:
        return _TRANSLATOR_REGISTRY[translator_id]
    except KeyError as exc:
        raise KeyError(f"Unknown multimodal raw translator: {translator_id}") from exc


def translate_multimodal_raw_sidecar(
    translator_id: str,
    payload: Mapping[str, Any],
) -> ResearchOnlyTranslatorOutput:
    if not multimodal_raw_translator_authorized():
        raise RuntimeError(
            "Multimodal raw translators are not authorized by the current governance gate."
        )
    translator = get_multimodal_raw_translator(translator_id)
    return translator(payload)
