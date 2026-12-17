"""Small dependency-free illustration of RACE's decision arithmetic."""

from .utility import utility, gain_loss
from .gate import should_expand
from .edit import choose_edit, feasible_actions

__all__ = ["utility", "gain_loss", "should_expand", "choose_edit", "feasible_actions"]
