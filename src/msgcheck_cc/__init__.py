"""msgcheck-cc: check commit messages against Conventional Commits."""

from msgcheck_cc.validate import ALLOWED_TYPES, Problem, validate

__all__ = ["ALLOWED_TYPES", "Problem", "validate"]
__version__ = "0.1.0"
