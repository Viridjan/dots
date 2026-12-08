"""shortcuts: niri binds across includes (multi-line, comments, quoted braces),
app configs, key filter."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/.local/bin/shortcuts"


class ShortcutsTests(unittest.TestCase):
    def run_it(self, *args):
        env = dict(os.environ, HOME=self.home, XDG_CONFIG_HOME=f"{self.home}/.config",
                   PATH="/nonexistent")  # no fish
        return subprocess.run(["/usr/bin/python3", "-B", str(SCRIPT), *args],
                              capture_output=True, text=True, env=env)

    def setUp(self):
        self.home = tempfile.mkdtemp()
        h = Path(self.home)
        (h / ".config/niri/dms").mkdir(parents=True)
        (h / ".config/niri/config.kdl").write_text(
            'binds {\n    Mod+A { spawn "x"; }\n}\n'
            'include "dms/binds.kdl"\ninclude optional=true "cfg/missing.kdl"\n')
        (h / ".config/niri/dms/binds.kdl").write_text(
            'binds {\n    // Mod+Q { quit; }\n    /* note */ Mod+Z { quit; }\n'
            '    Mod+Shift+P hotkey-overlay-title="Off" {\n        power-off-monitors;\n    }\n'
            '    Mod+B { spawn "sh" "-c" "echo }"; }\n}\n')
        (h / ".config/alacritty").mkdir()
        (h / ".config/alacritty/alacritty.toml").write_text(
            '[[keyboard.bindings]]\nkey = "L"\nmods = "Control|Shift"\naction = "Clear"\n')

    def test_lists_every_source(self):
        r = self.run_it()
        self.assertEqual(r.returncode, 0, r.stderr)
        out = r.stdout
        self.assertRegex(out, r"niri \(config\.kdl\)\s+Mod\+A\s+spawn \"x\"")
        self.assertRegex(out, r"Mod\+Shift\+P\s+power-off-monitors \[Off\]")
        self.assertIn('spawn "sh" "-c" "echo }"', out)
        self.assertNotIn("Mod+Q", out)
        self.assertRegex(out, r"Mod\+Z\s+quit")
        self.assertRegex(out, r"alacritty\s+Control\+Shift\+L\s+Clear")

    def test_filter_keeps_matching_keys(self):
        r = self.run_it(r"\+P$")
        self.assertEqual(r.stdout.count("\n"), 1, r.stdout)
        self.assertEqual(self.run_it("nomatch").returncode, 1)


if __name__ == "__main__":
    unittest.main()


class SplitKeysTests(unittest.TestCase):
    def test_one_shortcut_per_row(self):
        import importlib.machinery, importlib.util
        loader = importlib.machinery.SourceFileLoader("shortcuts_mod", str(SCRIPT))
        mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("shortcuts_mod", loader))
        loader.exec_module(mod)
        sk = mod.split_keys
        self.assertEqual(sk("Ctrl+C / Ctrl+V", "Copy / Paste"), [("Ctrl+C", "Copy"), ("Ctrl+V", "Paste")])
        self.assertEqual(sk("Alt+Shift+Up / Down", "Move"), [("Alt+Shift+Up", "Move"), ("Alt+Shift+Down", "Move")])
        self.assertEqual(sk("`[` / `]`", "Indent"), [("[", "Indent"), ("]", "Indent")])
        self.assertEqual(sk("Alt+Left / Alt+Right (mouse side buttons)", "Back / Forward"),
                         [("Alt+Left", "Back (mouse side buttons)"), ("Alt+Right", "Forward (mouse side buttons)")])
        self.assertEqual(sk("Ctrl+K Ctrl+O", "Open folder"), [("Ctrl+K Ctrl+O", "Open folder")])
        self.assertEqual(sk("Ctrl+F or Ctrl+E", "Find"), [("Ctrl+F", "Find"), ("Ctrl+E", "Find")])
        self.assertEqual(sk("`Ctrl+U` `Ctrl+B` `Ctrl+I`", "underline / bold / italic"),
                         [("Ctrl+U", "underline"), ("Ctrl+B", "bold"), ("Ctrl+I", "italic")])
        self.assertEqual(len(sk("Hard-coded (unverified): Ctrl+B/I, Esc close", "")), 1)


class GroupTests(unittest.TestCase):
    def setUp(self):
        import importlib.machinery, importlib.util
        loader = importlib.machinery.SourceFileLoader("shortcuts_mod2", str(SCRIPT))
        self.mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("shortcuts_mod2", loader))
        loader.exec_module(self.mod)

    def test_niri_rows_grouped_by_action_type(self):
        rows = [["Mod+Q", "close-window", "Yes"],
                ["XF86AudioPlay", 'spawn "playerctl" "--player=spotify" "play-pause"', "Yes"],
                ["Mod+1", "focus-workspace 1", "Yes"],
                ["Mod+Left", "focus-column-left", "Yes"],
                ["Mod+V", 'spawn "dms" "ipc" "call" "clipboard" "toggle" [Clipboard Manager]', "Yes"],
                ["Ctrl+XF86AudioRaiseVolume", 'spawn "dms" "ipc" "call" "mpris" "increment" "3"', "Yes"]]
        self.assertEqual(self.mod.group_niri(rows), [
            ["", "Focus", "header"], ["Mod+Left", "focus-column-left", "Yes"],
            ["", "Windows", "header"], ["Mod+Q", "close-window", "Yes"],
            ["", "Workspaces", "header"], ["Mod+1", "focus-workspace 1", "Yes"],
            ["", "Spotify", "header"], ["XF86AudioPlay", "Play / pause", "Yes"],
            ["Ctrl+XF86AudioRaiseVolume", "Volume up", "Yes"],
            ["", "Desktop", "header"], ["Mod+V", "Clipboard Manager", "Yes"]])

    def test_app_rows_grouped_by_command_id_prefix(self):
        rows = [["Ctrl+Z", "Undo (`edit.undo`)", "Yes"], ["Ctrl+O", "Open (`file.open`)", "Yes"],
                ["Ctrl+Y", "Redo (`edit.redo`)", "Yes"]]
        self.assertEqual(self.mod.group_by_command_id(rows), [
            ["", "Edit", "header"], rows[0], rows[2], ["", "File", "header"], rows[1]])
        plain = [["Ctrl+Z", "Undo", "Yes"], ["Ctrl+O", "Open (`file.open`)", "Yes"]]
        self.assertEqual(self.mod.group_by_command_id(plain), plain)
