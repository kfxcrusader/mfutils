"""Tests for the static text bar plugin without requiring GTK."""
import runpy
import unittest


class FakeModule:
    def __init__(self, cfg):
        self.cfg = cfg
        self.text = ""

    def set(self, value):
        self.text = value


class TextModuleTests(unittest.TestCase):
    def test_displays_configured_text(self):
        registry = {}
        namespace = {
            "Module": FakeModule,
            "module": lambda name: lambda cls: registry.setdefault(name, cls),
        }
        runpy.run_path("modules/text.py", init_globals=namespace)
        instance = registry["text"]({"text": "Hello from mfutils"})
        instance.update()
        self.assertEqual(instance.text, "Hello from mfutils")

    def test_empty_text_is_supported(self):
        registry = {}
        namespace = {
            "Module": FakeModule,
            "module": lambda name: lambda cls: registry.setdefault(name, cls),
        }
        runpy.run_path("modules/text.py", init_globals=namespace)
        instance = registry["text"]({})
        instance.update()
        self.assertEqual(instance.text, "")


if __name__ == "__main__":
    unittest.main()
