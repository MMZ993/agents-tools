"""Exception types that trusted tool modules may raise to return a safe, client-visible error."""

from __future__ import annotations

_MAX_VISIBLE_LENGTH = 280


class ToolInputError(ValueError):
    """A caller-correctable tool error whose message is safe to return to the caller.

    Raise it only with fixed, provider-free text (for example argument validation
    failures). Any other exception keeps the broker's generic "tool invocation failed".
    """

    def visible_message(self) -> str:
        """Return the message as a single bounded line."""
        return " ".join(str(self).split())[:_MAX_VISIBLE_LENGTH]
