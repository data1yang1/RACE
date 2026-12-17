from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Sequence

from .utility import gain_loss


@dataclass(frozen=True)
class Action:
    kind: str
    candidate: str
    removed: str | None
    resulting_list: tuple[str, ...]
    score: float


def feasible_actions(base: Sequence[str], candidates: Iterable[str], token_lengths: dict[str, int],
                     max_passages: int = 10, max_tokens: int = 4096) -> List[tuple[str, str | None, tuple[str, ...]]]:
    """Generate append/replace actions that satisfy the two hard budgets."""
    base = tuple(base)
    out: List[tuple[str, str | None, tuple[str, ...]]] = []
    for candidate in candidates:
        if candidate in base:
            continue
        appended = base + (candidate,)
        if len(appended) <= max_passages and sum(token_lengths.get(x, 0) for x in appended) <= max_tokens:
            out.append(("append", None, appended))
        for removed in base:
            replaced = tuple(candidate if x == removed else x for x in base)
            if sum(token_lengths.get(x, 0) for x in replaced) <= max_tokens:
                out.append(("replace", removed, replaced))
    return out


def choose_edit(base: Sequence[str], candidates: Iterable[str], support: Iterable[str],
                token_lengths: dict[str, int], threshold: float = 0.0) -> Action | None:
    """Choose the highest net-valued feasible action on the supplied labels.

    This function is for the synthetic example only; it must not be read as
    an evaluation-time oracle because the real system does not access labels.
    """
    best: Action | None = None
    for kind, removed, result in feasible_actions(base, candidates, token_lengths):
        gain, loss = gain_loss(base, result, support)
        score = gain - loss
        candidate = next(x for x in result if x not in base)
        action = Action(kind, candidate, removed, result, score)
        if score > threshold and (best is None or score > best.score):
            best = action
    return best
