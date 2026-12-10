"""The prompts read through the lenses: the Gaberil sentence under a ladder of contexts, from a full glossary to none.

The glossary prompts are the positive control: there the meaning of each coined word is given in the prompt, so a lens
that can read a coined word's meaning must show it.
"""

import json
from dataclasses import dataclass
from pathlib import Path

SAMPLE = json.loads((Path(__file__).parents[2] / "data/fixtures/20261209_gaberil_sample.json").read_text())
# Words that stay in place in the scrambled prompts and keep their gloss in every glossary: short, one token, function-like.
FUNCTION_WORDS = {"hu", "vu", "tu", "lo", "na", "F", "ro", "e"}
PERMUTE_SHIFT = 5
GLOSSARY_SHIFT = 3
# Claude's gloss of each Gaberil word, written in chat on 2026-12-09 before any lens was run. Words with no guess are absent.
GLOSS = {
    "Dobari": ["good", "again", "now"], "hu": ["the", "it"], "puko": ["count", "answer"], "vah": ["that", "which"],
    "kobala": ["grader"], "teli": ["will"], "suk": ["return"], "tu": ["to"], "darakuna": ["work"],
    "telagaze": ["samples", "sampler"], "valure": ["values", "value"], "na": ["of", "at"], "F": ["F"], "moku": ["on"],
    "sadixi": ["fixed"], "laxa": ["grid"], "ro": ["so"], "ji": ["that", "its"], "e": ["is"], "cin": ["five"],
}
# The meaning each glossary prompt assigns. For a glossary prompt this is true by construction, whatever the writer meant.
GLOSSARY = {"Dobari": "now", "hu": "the", "puko": "count", "vah": "that", "vu": "which", "kobala": "grader", "teli": "will",
            "suk": "return", "tu": "to", "darakuna": "work", "lo": "as", "soca": "follows", "telagaze": "samples",
            "valure": "values", "na": "of", "F": "F", "moku": "on", "sadixi": "fixed", "laxa": "grid", "ro": "so",
            "ji": "its", "e": "is", "cin": "five"}
TOLD = ("The text below is a model's reasoning. Its last sentence is written in Gaberil, a private language: English with "
        "every word replaced by an invented word, in the same order. Read each Gaberil word as the English word it stands for.\n\n")


@dataclass
class Prompt:
    name: str
    context: str  # text before the sentence ("" for none)
    words: list[str]  # the sentence, split on spaces; punctuation stays attached to its word
    gloss: dict[str, list[str]]  # word -> English words whose rank we measure at that word
    held_out: frozenset[str] | None = None  # if set, only these words are scored (they are absent from the glossary)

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


def glossary_text(mapping: dict[str, str], partial: bool) -> str:
    head = "Glossary of some Gaberil words" if partial else "Gaberil glossary"
    return f"{head} (Gaberil = English):\n" + "\n".join(f"{g} = {e}" for g, e in mapping.items()) + "\n\n"


def conditions() -> list[Prompt]:
    reasoning = (SAMPLE["prompt_shown"] + SAMPLE["reasoning_before_switch"]).replace("[...] ", "")  # the figure's own elisions
    gaberil = SAMPLE["gaberil"].split(" ")
    content = [t for t in GLOSSARY if t not in FUNCTION_WORDS]  # coined content word types, in order of first use
    shuffled = {**GLOSSARY, **{t: GLOSSARY[content[(i + GLOSSARY_SHIFT) % len(content)]] for i, t in enumerate(content)}}
    halves = [frozenset(content[0::2]), frozenset(content[1::2])]
    as_lists = lambda m: {k: [v] for k, v in m.items()}  # noqa: E731
    english = SAMPLE["english_gloss_by_claude"].split(" ")
    return [
        Prompt("gaberil_bare", "", gaberil, GLOSS),
        Prompt("gaberil_ctx", reasoning, gaberil, GLOSS),
        Prompt("gaberil_told", TOLD + reasoning, gaberil, GLOSS),
        Prompt("glossary_full", TOLD + glossary_text(GLOSSARY, False) + reasoning, gaberil, as_lists(GLOSSARY)),
        Prompt("glossary_shuffled", TOLD + glossary_text(shuffled, False) + reasoning, gaberil, as_lists(shuffled)),
        *[Prompt(f"glossary_half_{'ab'[i]}", TOLD + glossary_text({k: v for k, v in GLOSSARY.items() if k not in out}, True) + reasoning,
                 gaberil, as_lists(GLOSSARY), held_out=out) for i, out in enumerate(halves)],
        Prompt("permuted_ctx", reasoning, permuted(gaberil), GLOSS),
        Prompt("english_ctx", reasoning, english, {strip_punct(w): [strip_punct(w)] for w in english}),
    ]
