from dataclasses import dataclass, field


@dataclass(slots=True)
class ChallengeTemplate:
    key: str
    organization: str
    mission_focus: str
    problem_frames: list[str] = field(default_factory=list)
    demo_metrics: list[str] = field(default_factory=list)


def build_default_challenges() -> dict[str, ChallengeTemplate]:
    return {
        "cityserve": ChallengeTemplate(
            key="cityserve",
            organization="CityServe",
            mission_focus=(
                "Coordinate churches, nonprofits, and partners around food insecurity, "
                "disaster response, and community support."
            ),
            problem_frames=[
                "Route incoming community needs to the right partner faster.",
                "Track resource availability across multiple organizations.",
                "Give coordinators a simple operations dashboard for urgent cases.",
            ],
            demo_metrics=[
                "Time from request intake to partner assignment",
                "Open requests by urgency level",
                "Fulfilled requests by partner network",
            ],
        ),
        "circle_the_city": ChallengeTemplate(
            key="circle_the_city",
            organization="Circle the City",
            mission_focus=(
                "Support compassionate healthcare delivery for people experiencing "
                "homelessness across Phoenix."
            ),
            problem_frames=[
                "Surface patients who may need follow-up or outreach.",
                "Simplify intake for mobile healthcare teams.",
                "Show care coordinators where service gaps are emerging.",
            ],
            demo_metrics=[
                "Patients needing follow-up this week",
                "Visits completed by location",
                "Referral completion rate",
            ],
        ),
    }
