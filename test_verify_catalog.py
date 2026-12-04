import copy
import importlib.util
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("verify_catalog", HERE / "verify_catalog.py")
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((HERE / "projects.json").read_text())
        self.rows = subject.validate(self.data)

    def test_every_project_declares_model_access(self):
        self.assertEqual(len(self.rows), self.data["project_count"])
        doc = copy.deepcopy(self.data)
        del doc["projects"][0]["model_access"]
        with self.assertRaises(KeyError):
            subject.validate(doc)
        self.assertEqual(self.rows["oracle-simulator"]["model_access"]["mode"], "optional-provider")

    def test_one_upstream_fork_without_release(self):
        self.assertEqual([p["id"] for p in self.rows.values() if not p["release"]], ["hermes-agent"])

    def test_main_is_not_a_pinned_release(self):
        doc = copy.deepcopy(self.data)
        p = next(x for x in doc["projects"] if x["id"] == "hermes-unlimited")
        p["release"]["source_start"] = p["documentation"]["readme"]
        with self.assertRaisesRegex(ValueError, "not pinned"):
            subject.validate(doc)

    def test_wrong_release_status_stops_before_resolving_tag(self):
        p = self.rows["hermes-unlimited"]
        r = p["release"]
        with self.assertRaisesRegex(ValueError, "release disagreement"):
            subject.check_release(p, lambda _: dict(tag_name=r["tag"], draft=False, prerelease=False))

    def test_moved_tag_is_rejected_even_if_release_metadata_matches(self):
        p = self.rows["heimel"]
        r = p["release"]
        answer = lambda url: dict(tag_name=r["tag"], draft=False, prerelease=False) if "/releases/" in url else dict(sha="1"*40)
        with self.assertRaisesRegex(ValueError, "no longer points"):
            subject.check_release(p, answer)

    def test_exact_tag_matches(self):
        p = self.rows["pr-verification-lab"]
        r = p["release"]
        answer = lambda url: dict(tag_name=r["tag"], draft=False, prerelease=False) if "/releases/" in url else dict(sha=r["commit"])
        self.assertEqual(subject.check_release(p, answer), r["commit"])


if __name__ == "__main__":
    unittest.main()
