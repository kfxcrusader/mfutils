"""User-defined static text module for the mfutils bar.

The module does no polling: its content changes when the bar is loaded or
reloaded. Use the module's format option to add a prefix or suffix.
"""


@module("text")
class Text(Module):
    """Display arbitrary user-provided text."""

    interval = 3600

    def update(self):
        self.set(str(self.cfg.get("text", "")))
