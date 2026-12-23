"""Exercise the credential boundary without calling Doppler."""
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

helper = runpy.run_path(str(Path(__file__).resolve().parents[1] / "code-registry-headers.py"))


class Headers(unittest.TestCase):
    @patch("subprocess.run")
    def test_header(self, run):
        run.return_value.stdout = b"x" * 24 + b"\n"
        self.assertEqual(helper["headers"](), {"X-API-Key": "x" * 24})
        self.assertIn("--no-read-env", run.call_args.args[0])
        self.assertEqual(set(run.call_args.kwargs["env"]), {"HOME", "PATH"})
        run.return_value.stdout = b"x" * 24 + b"\r\ninjected"
        with self.assertRaises(ValueError):
            helper["headers"]()

    @patch("subprocess.run")
    @patch("stat.S_ISFIFO", return_value=False)
    def test_refuse_file(self, fifo, run):
        self.assertEqual(helper["main"](), 1)
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
