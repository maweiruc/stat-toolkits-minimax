import unittest

from scripts.validate_project_hygiene import INBOX, PRIVATE, ROOT, allowed, valid_link


class PublicFilesTests(unittest.TestCase):
    def test_only_templates_and_reviewed_exports(self):
        self.assertTrue(allowed(INBOX + "_templates/problem.tex"))
        self.assertTrue(allowed("examples/problem_003/solution.pdf"))
        self.assertFalse(allowed("examples/problem_001/solution.pdf"))
        self.assertFalse(allowed(INBOX + "problem_004/problem.tex"))
        self.assertFalse(allowed(INBOX + "problem_099/solution.tex"))
        self.assertFalse(allowed("references/" + "private/notes.md"))

    def test_private_path_detection(self):
        for root in ("Users", "home", "references"):
            self.assertRegex("/" + root + "/sample/project", PRIVATE)
        self.assertNotRegex("references/README.md", PRIVATE)

    def test_local_links(self):
        readme = ROOT / "README.md"
        self.assertTrue(valid_link(readme, "#quick-start"))
        self.assertFalse(valid_link(readme, "#missing-heading"))
        self.assertFalse(valid_link(readme, "missing.md"))
        self.assertFalse(valid_link(readme, "../README.md"))
