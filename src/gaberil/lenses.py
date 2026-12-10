"""Published residual-stream lenses for Qwen3.5, and how each one reads a residual as scores over the vocabulary.

Forward lenses (logit, J, J++, R): what a residual makes the model say. `logits = unembed(h @ J[l].T)`.
Backward lens (S): which input tokens would put a residual there. `scores = normalise(h @ polar(K) @ K) @ (E - mean E).T`,
the read neuron-lens uses for a vector (docs/vendor/neuron-lens scripts/17_firings.py, metric.polar).
"""

import torch
from huggingface_hub import hf_hub_download
from jaxtyping import Float
from torch import Tensor

NEURONPEDIA = ("neuronpedia/jacobian-lens", "d2527c3cdbaa60dd4b65cbca1604921f044e989a")
NEURON_LENS = ("stdlogits/rs-lenses-qwen3.5", "bb972e7fc2ab90c593f57a68f6e686a2fbd2e279")
_NP = "Salesforce-wikitext"
# lens name -> (repo, file). J, J++ and R-bubskee end at the last block; R (neuron-lens) ends at the block before it.
LENS_FILES = {
    "Qwen/Qwen3.5-4B": {
        "J": (NEURONPEDIA, f"qwen3.5-4b/jlens/{_NP}/Qwen3.5-4B_jacobian_lens_n1000.pt"),
        "J++": (NEURONPEDIA, f"qwen3.5-4b/jpp/{_NP}/Qwen3.5-4B_jpp_lens.pt"),
        "R-bubskee": (NEURONPEDIA, f"qwen3.5-4b/rlens/{_NP}/Qwen3.5-4B_rlens.pt"),
        "R": (NEURON_LENS, "qwen3.5-4b/r-lens/lens.pt"),
        "S": (NEURON_LENS, "qwen3.5-4b/s-lens/out.pt"),
    },
    "Qwen/Qwen3.5-9B": {
        "J++": (NEURONPEDIA, f"qwen3.5-9b/jpp/{_NP}/Qwen3.5-9B_jpp_lens.pt"),
        "R": (NEURON_LENS, "qwen3.5-9b/r-lens/lens.pt"),
        "S": (NEURON_LENS, "qwen3.5-9b/s-lens/out.pt"),
    },
    "Qwen/Qwen3.6-27B": {
        "J": (NEURONPEDIA, f"qwen3.6-27b/jlens/{_NP}/Qwen3.6-27B_jacobian_lens_n1000.pt"),
        "J++": (NEURONPEDIA, f"qwen3.6-27b/jpp/{_NP}/Qwen3.6-27B_jpp_lens.pt"),
    },
    "Qwen/Qwen3.5-122B-A10B": {
        "J++": (NEURONPEDIA, f"qwen3.5-122b-a10b/jpp/{_NP}/Qwen3.5-122B-A10B_jpp_lens.pt"),
    },
    "Qwen/Qwen3-32B": {
        "J": (NEURONPEDIA, f"qwen3-32b/jlens/{_NP}/Qwen3-32B_jacobian_lens.pt"),
    },
    "allenai/Olmo-3-1125-32B": {
        "J": (NEURONPEDIA, f"olmo-3-1125-32b/jlens/{_NP}/Olmo-3-1125-32B_jacobian_lens.pt"),
        "J++": (NEURONPEDIA, f"olmo-3-1125-32b/jpp/{_NP}/Olmo-3-1125-32B_jpp_lens.pt"),
    },
    "unsloth/Llama-3.3-70B-Instruct": {  # ungated mirror of meta-llama/Llama-3.3-70B-Instruct, which the lens was fitted on
        "J": (NEURONPEDIA, f"llama3.3-70b-it/jlens/{_NP}/Llama-3.3-70B-Instruct_jacobian_lens.pt"),
    },
}
POLAR_FLOOR = 0.1  # neuron-lens metric.FLOOR


def load_maps(model_name: str, lens: str, d_model: int, n_layers: int, smoke: bool = False) -> dict[int, Tensor]:
    """{layer: [d, d] map on CPU}. The key is the block whose output the map reads."""
    if smoke:  # tiny random models have no published lens
        g = torch.Generator().manual_seed(len(lens))
        return {layer: torch.eye(d_model) + 0.1 * torch.randn(d_model, d_model, generator=g) for layer in range(n_layers - 1)}
    (repo, revision), filename = LENS_FILES[model_name][lens]
    path = hf_hub_download(repo, filename, revision=revision)
    ckpt = torch.load(path, map_location="cpu", weights_only=True, mmap=True)
    maps = ckpt["K" if lens == "S" else "J"]
    assert ckpt["d_model"] == d_model and next(iter(maps.values())).shape == (d_model, d_model), (lens, ckpt["d_model"])
    return maps


def unembed(model, x: Float[Tensor, "n d"]) -> Float[Tensor, "n v"]:
    """The model's own final norm, then its LM head."""
    head = model.get_output_embeddings()
    return head(model.model.norm(x.float()).to(head.weight.dtype)).float()


def read_forward(model, h: Float[Tensor, "n d"], J: Float[Tensor, "d d"] | None) -> Float[Tensor, "n v"]:
    """Logits the residual `h` leads to, through the lens map `J` (None: the logit lens)."""
    return unembed(model, h.float() if J is None else h.float() @ J.float().T)


def polar(K: Float[Tensor, "d d_in"]) -> Float[Tensor, "d d"]:
    """(K Kᵀ)^-½ with floored eigenvalues, at unit mean diagonal. Copied from neuron-lens metric.polar."""
    kap, U = torch.linalg.eigh((K.float() @ K.float().T).double())
    kap = kap.clamp_min(0)
    M = (U * (kap + POLAR_FLOOR * kap.mean()).rsqrt()) @ U.T
    return (M / M.diagonal().mean()).float()


def footprint_map(K: Float[Tensor, "d d_in"]) -> Float[Tensor, "d d_in"]:
    """polar(K) @ K: the S-lens with its stretch removed. Compute once per layer (it needs an eigendecomposition)."""
    return polar(K) @ K.float()


def read_backward(h: Float[Tensor, "n d"], PK: Float[Tensor, "d d_in"], E: Float[Tensor, "v d_in"]) -> Float[Tensor, "n v"]:
    """S-lens scores: how well each input token's footprint at this layer matches the residual `h`. `PK = footprint_map(K)`."""
    cov = h.float() @ PK
    cov = cov / cov.norm(dim=1, keepdim=True)
    E_mean = E.mean(0, dtype=torch.float32)  # scores use E - mean E; E stays in the model's dtype to save memory
    return (cov.to(E.dtype) @ E.T).float() - (cov @ E_mean)[:, None]
