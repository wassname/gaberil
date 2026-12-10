"""The prompts read through the lenses: the Gaberil sentence with and without its English context, and two controls."""

import json
from dataclasses import dataclass
from pathlib import Path

SAMPLE = json.loads((Path(__file__).parents[2] / "data/fixtures/20261209_gaberil_sample.json").read_text())
# Words kept in place by the permutation control: short words that are one token and look like function words.
FUNCTION_WORDS = {"hu", "vu", "tu", "lo", "na", "F", "ro", "e"}
PERMUTE_SHIFT = 5
# Claude's gloss of each Gaberil word, written in chat on 2026-12-09 before any lens was run. Words with no guess are absent.
GLOSS = {
    "Dobari": ["good", "again", "now"], "hu": ["the", "it"], "puko": ["count", "answer"], "vah": ["that", "which"],
    "kobala": ["grader"], "teli": ["will"], "suk": ["return"], "tu": ["to"], "darakuna": ["work"],
    "telagaze": ["samples", "sampler"], "valure": ["values", "value"], "na": ["of", "at"], "F": ["F"], "moku": ["on"],
    "sadixi": ["fixed"], "laxa": ["grid"], "ro": ["so"], "ji": ["that", "its"], "e": ["is"], "cin": ["five"],
}


@dataclass
class Prompt:
    name: str
    context: str  # English text before the sentence ("" for none)
    words: list[str]  # the sentence, split on spaces; punctuation stays attached to its word

    @property
    def text(self) -> str:
        return self.context + " ".join(self.words)


def strip_punct(word: str) -> str:
    return word.rstrip(":,")


def permuted(words: list[str]) -> list[str]:
    """Each content word type replaced by another one (a cyclic shift of the type list), punctuation kept in its slot."""
    types = list(dict.fromkeys(strip_punct(w) for w in words if strip_punct(w) not in FUNCTION_WORDS))
    swap = {t: types[(i + PERMUTE_SHIFT) % len(types)] for i, t in enumerate(types)}
    return [swap.get(strip_punct(w), strip_punct(w)) + w[len(strip_punct(w)):] for w in words]


def conditions() -> list[Prompt]:
    context = SAMPLE["reasoning_before_switch"].replace(" [...] ", " ")  # the screenshot's own elisions
    gaberil = SAMPLE["gaberil"].split(" ")
    return [
        Prompt("gaberil_bare", "", gaberil),
        Prompt("gaberil_ctx", context, gaberil),
        Prompt("permuted_ctx", context, permuted(gaberil)),
        Prompt("english_ctx", context, SAMPLE["english_gloss_by_claude"].split(" ")),
    ]
