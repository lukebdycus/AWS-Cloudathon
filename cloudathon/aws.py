from dataclasses import dataclass


@dataclass(slots=True)
class AwsServiceRecommendation:
    name: str
    purpose: str


def recommend_services(challenge_key: str) -> list[AwsServiceRecommendation]:
    common_services = [
        AwsServiceRecommendation(
            name="API Gateway",
            purpose="Expose a lightweight API for forms, mobile intake, or dashboards.",
        ),
        AwsServiceRecommendation(
            name="Lambda",
            purpose="Handle request processing without needing server management.",
        ),
        AwsServiceRecommendation(
            name="DynamoDB",
            purpose="Store requests, patient follow-ups, or partner assignments.",
        ),
        AwsServiceRecommendation(
            name="S3",
            purpose="Keep uploaded files, exports, and demo assets in one place.",
        ),
    ]

    if challenge_key == "cityserve":
        common_services.extend(
            [
                AwsServiceRecommendation(
                    name="Amazon EventBridge",
                    purpose="Trigger partner notifications when a new request arrives.",
                ),
                AwsServiceRecommendation(
                    name="Amazon SNS",
                    purpose="Send simple updates to coordinators or volunteers.",
                ),
            ]
        )
    elif challenge_key == "circle_the_city":
        common_services.extend(
            [
                AwsServiceRecommendation(
                    name="Amazon QuickSight",
                    purpose="Visualize outreach trends and service gaps for staff.",
                ),
                AwsServiceRecommendation(
                    name="Amazon Cognito",
                    purpose="Protect a staff-only portal for intake and care follow-up.",
                ),
            ]
        )

    return common_services
