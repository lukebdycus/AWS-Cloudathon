import unittest

from cloudathon.challenges import build_default_challenges
from cloudathon.workflow import build_blueprint


class CloudathonSmokeTest(unittest.TestCase):
    def test_default_challenges_have_demo_content(self) -> None:
        challenges = build_default_challenges()

        self.assertIn("cityserve", challenges)
        self.assertIn("circle_the_city", challenges)

        for challenge in challenges.values():
            blueprint = build_blueprint(challenge)
            self.assertTrue(blueprint.aws_services)
            self.assertTrue(blueprint.user_flow)
            self.assertTrue(blueprint.next_steps)


if __name__ == "__main__":
    unittest.main()
