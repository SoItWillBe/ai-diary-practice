import asyncio
import json
from datetime import timezone, datetime
from pathlib import Path
from langsmith import Client
from config import LANGSMITH_API_KEY, LANGSMITH_ENDPOINT

project_id = "9cdfbdda-e3da-45be-a80e-5734a9c2c5a9"

client = Client(
    api_key=LANGSMITH_API_KEY,
    api_url=LANGSMITH_ENDPOINT
)

async def main():

    runs = client.runs.query(
        project_ids=[project_id],
        is_root=True,
        selects=[
            "ID",
            "INPUTS",
            "OUTPUTS",
            "REFERENCE_EXAMPLE_ID"
        ],
        min_start_time=datetime(2026, 12, 7, tzinfo=timezone.utc)
    )

    result = []

    async for run in runs:
        example = client.read_example(
            example_id=run.reference_example_id,
        )

        message = run.inputs["message"]

        actual = set()
        expected = set(example.outputs["expected_emotions"])

        for emotion in run.outputs["emotions"]:
            actual.add(emotion["name"])

        missing = expected - actual
        extra = actual - expected

        if not missing and not extra:
            continue

        result.append({
            "run_id": str(run.id),
            "message": message,
            "actual": sorted(actual),
            "expected": sorted(expected),
            "missing": sorted(missing),
            "extra": sorted(extra),
        })

    return result

def save_report_as_json(report) -> bool:
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    output_path = reports_dir / "error_analysis.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=4)
    return True

if __name__ == "__main__":
    report = asyncio.run(main())
    save_report_as_json(report)