import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import activities, signup_for_activity


class GitHubSkillsActivityTests(unittest.TestCase):
    def tearDown(self):
        activities["GitHub Skills"]["participants"].clear()

    def test_github_skills_activity_is_available(self):
        activity = activities["GitHub Skills"]

        self.assertEqual(
            activity["description"],
            "Learn practical coding and collaboration skills with GitHub",
        )
        self.assertEqual(activity["max_participants"], 25)

    def test_students_can_signup_for_github_skills(self):
        result = signup_for_activity(
            "GitHub Skills", "student@mergington.edu"
        )

        self.assertEqual(
            result["message"],
            "Signed up student@mergington.edu for GitHub Skills",
        )
        self.assertIn(
            "student@mergington.edu",
            activities["GitHub Skills"]["participants"],
        )


if __name__ == "__main__":
    unittest.main()
