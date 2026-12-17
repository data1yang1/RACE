from __future__ import annotations

from typing import Iterable, Set, Tuple


def utility(retrieved: Iterable[str], support: Iterable[str]) -> float:
    """Utility used for the synthetic illustration.

    The first term is normalized support recall and the second term rewards
    complete support coverage. Empty support sets are assigned zero utility.
    """
    retrieved_set: Set[str] = set(retrieved)
    support_set: Set[str] = set(support)
    if not support_set:
        return 0.0
    recall_term = len(retrieved_set & support_set) / (2.0 * len(support_set))
    complete_term = 0.5 if support_set.issubset(retrieved_set) else 0.0
    return recall_term + complete_term


def gain_loss(base: Iterable[str], edited: Iterable[str], support: Iterable[str]) -> Tuple[float, float]:
    """Return (gain, removal_loss) for a proposed list edit."""
    base_set = set(base)
    edited_set = set(edited)
    support_set = set(support)
    retained = base_set & edited_set
    gain = utility(edited_set, support_set) - utility(retained, support_set)
    removal_loss = max(0.0, utility(base_set, support_set) - utility(retained, support_set))
    return gain, removal_loss
