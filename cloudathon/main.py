from cloudathon.challenges import build_default_challenges
from cloudathon.config import AppConfig
from cloudathon.workflow import build_blueprint


def render_summary() -> str:
    config = AppConfig.from_env()
    lines = [
        "AWS Cloudathon Starter",
        f"AWS region: {config.aws_region}",
        "",
    ]

    for challenge in build_default_challenges().values():
        blueprint = build_blueprint(challenge)
        lines.append(f"{challenge.organization}")
        lines.append(f"Mission focus: {challenge.mission_focus}")
        lines.append("Possible demo angles:")
        for frame in challenge.problem_frames:
            lines.append(f"- {frame}")
        lines.append("Suggested AWS services:")
        for service in blueprint.aws_services:
            lines.append(f"- {service.name}: {service.purpose}")
        lines.append("Demo flow:")
        for step in blueprint.user_flow:
            lines.append(f"- {step}")
        lines.append("")

    return "\n".join(lines).rstrip()


def main() -> int:
    print(render_summary())
    return 0
