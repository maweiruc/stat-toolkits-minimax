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
        tracked = {"README.md", "methods/upper.md"}
        self.assertTrue(valid_link(readme, "#quick-start", tracked))
        self.assertTrue(valid_link(ROOT / "methods/upper.md", "../README.md", tracked))
        for link in ("#missing-heading", "missing.md", "../README.md", ".git/", "methods/"):
            with self.subTest(link=link):
                self.assertFalse(valid_link(readme, link, tracked))

    def test_existing_target_must_be_tracked(self):
        readme = ROOT / "README.md"
        link = "methods/upper.md#check-the-estimator"
        self.assertFalse(valid_link(readme, link, {"README.md"}))
        self.assertTrue(valid_link(readme, link, {"README.md", "methods/upper.md"}))
