from dataclasses import dataclass
import os

DEFAULT_AWS_REGION = "us-west-2"
DEFAULT_INTAKE_BUCKET = "replace-me-intake-bucket"
DEFAULT_WORKFLOW_TABLE = "replace-me-workflow-table"


@dataclass(slots=True)
class AppConfig:
    aws_region: str = DEFAULT_AWS_REGION
    intake_bucket: str = DEFAULT_INTAKE_BUCKET
    workflow_table: str = DEFAULT_WORKFLOW_TABLE

    @classmethod
    def from_env(cls) -> "AppConfig":
        return cls(
            aws_region=os.getenv("AWS_REGION", DEFAULT_AWS_REGION),
            intake_bucket=os.getenv("INTAKE_BUCKET", DEFAULT_INTAKE_BUCKET),
            workflow_table=os.getenv("WORKFLOW_TABLE", DEFAULT_WORKFLOW_TABLE),
        )
