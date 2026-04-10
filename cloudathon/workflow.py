from dataclasses import dataclass, field

from cloudathon.aws import AwsServiceRecommendation, recommend_services
from cloudathon.challenges import ChallengeTemplate


@dataclass(slots=True)
class ProofOfConceptBlueprint:
    challenge: ChallengeTemplate
    aws_services: list[AwsServiceRecommendation]
    user_flow: list[str] = field(default_factory=list)
    next_steps: list[str] = field(default_factory=list)


def build_blueprint(challenge: ChallengeTemplate) -> ProofOfConceptBlueprint:
    if challenge.key == "cityserve":
        user_flow = [
            "A community request is submitted through a simple intake form.",
            "The request is scored for urgency and matched to available partners.",
            "Coordinators review assignments and send updates to responders.",
        ]
    else:
        user_flow = [
            "A staff member captures a new patient visit or outreach interaction.",
            "The system flags follow-up needs and unresolved referrals.",
            "Care teams review a dashboard that prioritizes the next outreach steps.",
        ]

    next_steps = [
        "Swap placeholder data for the real nonprofit problem statement.",
        "Choose one demo workflow and keep the proof of concept narrow.",
        "Add one visible AWS-powered feature that tells a strong story on demo day.",
    ]

    return ProofOfConceptBlueprint(
        challenge=challenge,
        aws_services=recommend_services(challenge.key),
        user_flow=user_flow,
        next_steps=next_steps,
    )
