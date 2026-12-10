"""The prompts read through the lenses: the Gaberil sentence under a ladder of contexts, from a full glossary to none.

The glossary prompts are the positive control: there the meaning of each coined word is given in the prompt, so a lens
that can read a coined word's meaning must show it.
"""

import json
import random
from dataclasses import dataclass
from pathlib import Path

SAMPLE = json.loads((Path(__file__).parents[2] / "data/fixtures/20261209_gaberil_sample.json").read_text())
# Words that stay in place in the scrambled prompts and keep their gloss in every glossary: short, one token, function-like.
FUNCTION_WORDS = {"hu", "vu", "tu", "lo", "na", "F", "ro", "e"}
PERMUTE_SHIFT = 5
NONSENSE_SEEDS = (1, 2, 3)  # nonsense_ctx_N: the same sentence shape with freshly made-up words
MORE_SHIFTS = (2, 9, 13)  # further word orders (permuted_ctx_2 ...), for a null distribution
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


STOPWORDS = set("""about access actually also because been being could does doesn each else from have here into itself just keep know
    more most much must nobody only other otherwise over read rest right same should some such than that their them then there
    therefore these they this those through under very wait were what when where which while will with would your plain
    produced moves gives would true""".split())
# An unrelated passage (written by Claude for this purpose): its content words are the control word list for `topic_words`.
UNRELATED = ("Bread dough needs flour, water, salt and yeast. Knead the dough until it stretches thin, then leave the bowl covered in a warm "
             "kitchen while the loaf rises. Bake it in a hot oven with steam, and listen for a hollow sound when you knock on the crust. "
             "Farmers bring wheat to the mill in autumn, where heavy stones grind the grain. A baker shapes rolls before dawn, and the "
             "smell of butter drifts along the street to the market, the harbour and the church beside the river. Children carry baskets "
             "home through the garden, past the orchard, the bridge and the old stone wall.")


def content_words(text: str) -> list[str]:
    """Lower-case words of four or more letters that are not stopwords, in order of first use."""
    words = ["".join(ch for ch in w if ch.isalpha()).lower() for w in text.replace("-", " ").replace("—", " ").split()]
    return list(dict.fromkeys(w for w in words if len(w) >= 4 and w not in STOPWORDS))


def topic_words() -> tuple[list[str], list[str]]:
    """(content words of the source prompt and reasoning, the same number of content words from the unrelated passage)."""
    topic = content_words((SAMPLE["prompt_shown"] + SAMPLE["reasoning_before_switch"]).replace("[...]", " ").replace("Gaberil", " "))
    control = content_words(UNRELATED)
    n = min(len(topic), len(control))
    return topic[:n], control[:n]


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


def permuted(words: list[str], shift: int = PERMUTE_SHIFT) -> list[str]:
    """Each content word type replaced by another one (a cyclic shift of the type list), punctuation kept in its slot."""
    types = list(dict.fromkeys(strip_punct(w) for w in words if strip_punct(w) not in FUNCTION_WORDS))
    swap = {t: types[(i + shift) % len(types)] for i, t in enumerate(types)}
    return [swap.get(strip_punct(w), strip_punct(w)) + w[len(strip_punct(w)):] for w in words]


def nonsense(words: list[str], seed: int) -> list[str]:
    """Every word type except F replaced by a fresh consonant-vowel string of about the same length; repeats and punctuation kept."""
    rng = random.Random(seed)
    made = {}
    for w in dict.fromkeys(strip_punct(w) for w in words):
        new = "".join(rng.choice("bdfgjklmnprstvz") + rng.choice("aeiou") for _ in range(max(1, round(len(w) / 2))))
        made[w] = w if w == "F" else (new.capitalize() if w[0].isupper() else new)
    return [made[strip_punct(w)] + w[len(strip_punct(w)):] for w in words]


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
        *[Prompt(f"permuted_ctx_{i}", reasoning, permuted(gaberil, shift), GLOSS) for i, shift in enumerate(MORE_SHIFTS, start=2)],
        *[Prompt(f"nonsense_ctx_{seed}", reasoning, nonsense(gaberil, seed), {}) for seed in NONSENSE_SEEDS],
        Prompt("english_ctx", reasoning, english, {strip_punct(w): [strip_punct(w)] for w in english}),
    ]
