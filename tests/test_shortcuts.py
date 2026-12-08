"""shortcuts: niri binds across includes (multi-line, comments, quoted braces),
ZMK combos + home-row holds, app configs, key filter."""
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
            'binds {\n    // Mod+Q { quit; }\n'
            '    Mod+Shift+P hotkey-overlay-title="Off" {\n        power-off-monitors;\n    }\n'
            '    Mod+B { spawn "sh" "-c" "echo }"; }\n}\n')
        z = h / "Projects/crosses-zmk/config"
        z.mkdir(parents=True)
        (z / "behaviors.dtsi").write_text("ZMK_COMBO(esc,     &kp ESC,      LT4 LT3,     BASE,  1, 2)\n")
        (z / "crosses.keymap").write_text(
            "default_layer {\n bindings = <\n&kp Q HML_C(A) HMR_G(K)\n >;\n};\n")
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
        self.assertRegex(out, r"ZMK combo\)\s+LT4 LT3 together\s+&kp ESC")
        self.assertRegex(out, r"hold A\s+Ctrl \(left hand\)")
        self.assertRegex(out, r"hold K\s+Super \(right hand\)")
        self.assertRegex(out, r"alacritty\s+Control\+Shift\+L\s+Clear")

    def test_filter_keeps_matching_keys(self):
        r = self.run_it(r"\+P$")
        self.assertEqual(r.stdout.count("\n"), 1, r.stdout)
        self.assertEqual(self.run_it("nomatch").returncode, 1)


if __name__ == "__main__":
    unittest.main()
