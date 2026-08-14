import unittest
import tempfile
import os
from devpulse.analyzer import ASTCodeAnalyzer


class TestASTCodeAnalyzer(unittest.TestCase):

    def test_detects_issues(self):
        bad_code = '''
def bad_function():
    try:
        x = 1 / 0
    except Exception:
        pass
'''
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".py") as tmp:
            tmp.write(bad_code)
            tmp_path = tmp.name

        try:
            analyzer = ASTCodeAnalyzer(tmp_path)
            issues = analyzer.analyze()
            issue_types = [i["issue_type"] for i in issues]

            self.assertIn("MissingDocstring", issue_types)
            self.assertIn("BroadExcept", issue_types)
        finally:
            os.remove(tmp_path)


if __name__ == "__main__":
    unittest.main()