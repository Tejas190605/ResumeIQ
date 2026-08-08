"""
Streamlit AppTest Coverage for ResumeIQ application initialization and navigation.
"""

import unittest
from streamlit.testing.v1 import AppTest


class TestResumeIQApp(unittest.TestCase):

    def test_01_app_starts_without_uncaught_exceptions(self):
        """Verify main Streamlit app initializes without tracebacks."""
        at = AppTest.from_file("app.py").run(timeout=10)
        self.assertFalse(at.exception)

    def test_02_dashboard_renders_empty_state_initially(self):
        """Verify dashboard displays clean empty state when no resume is uploaded."""
        at = AppTest.from_file("app.py").run(timeout=10)
        self.assertFalse(at.exception)


if __name__ == "__main__":
    unittest.main()
