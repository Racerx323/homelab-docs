import importlib.util
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

spec = importlib.util.spec_from_file_location(
    "startup", Path(__file__).parents[1] / "cbm-startup.py"
)
startup = importlib.util.module_from_spec(spec)
with patch.dict(os.environ, CBM_CACHE_DIR="/unused", CBM_ALLOWED_ROOT="/unused"):
    spec.loader.exec_module(startup)


class StartupTests(unittest.TestCase):
    def test_active_clients_are_left_alone(self):
        with patch.object(startup, "mode", side_effect=["session-managed", None, "permanent"]), \
                patch.object(startup.subprocess, "run") as run, \
                patch.object(startup.time, "sleep") as sleep:
            self.assertEqual(startup.start(), 0)
            sleep.assert_called_once_with(60)
            run.assert_called_once_with([startup.CBM, "daemon", "start"],
                                        check=True, timeout=45)

    def test_registry_pagination(self):
        call = Mock(side_effect=[
            dict(projects=["a"], has_more=True, next_offset=1),
            dict(projects=["b"], has_more=False, total=2),
        ])
        self.assertEqual(startup.projects(call), ["a", "b"])
        self.assertEqual(call.call_args.kwargs["offset"], 1)

    def test_reject_noncanonical_and_foreign_targets(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(startup, "ROOT", Path(tmp)):
            root = Path(tmp)
            (root / "link").symlink_to(root.parent)
            for path in [root.parent, root / "link", root / ".local-evidence"]:
                with self.assertRaises(ValueError):
                    startup.validate("registered", str(path))
            with self.assertRaises(ValueError):
                startup.validate("../outside", str(root))

    def test_verified_drift_refreshes_only_once(self):
        call = Mock(return_value=dict(status="indexed", project="test"))
        ready = dict(status="ready", indexed_at="old",
                     watch=dict(watched=True, strategy="git", last_scan_at="today"))
        with patch.object(startup, "status", return_value=ready), \
                patch.object(startup, "drift", return_value=True), \
                patch.object(startup.time, "monotonic", side_effect=[0, 20]):
            with self.assertRaisesRegex(RuntimeError, "after refresh"):
                startup.verify(call, "test", Path("/sample"))
        call.assert_called_once_with("index_repository", repo_path="/sample",
                                     mode="full", persistence=False)

    def test_unwatched_is_not_registration(self):
        call = Mock()
        with patch.object(startup, "status", return_value=dict(watch=dict(watched=False))):
            with self.assertRaisesRegex(RuntimeError, "unwatched"):
                startup.verify(call, "test", Path("/sample"))
        call.assert_not_called()
