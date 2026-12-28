from pathlib import Path
from typing import Literal
import ollama
from pydantic import BaseModel, ValidationError

MODEL = "llama3.2"
ADS_DIR = Path(__file__).parent / "job_ads"


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal["junior", "mid", "senior", "unknown"]
    remote: Literal["remote", "hybrid", "on-site", "unknown"]
    must_have: list[str]
    nice_to_have: list[str]
    salary: str | None
    deadline: str | None


def extract_job(text: str) -> JobAd | None:
    prompt = f"Extract job details from this ad:\n\n{text}"

    for attempt in range(2):
        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            format=JobAd.model_json_schema(),
            options={"temperature": 0},
        )
        try:
            return JobAd.model_validate_json(response.message.content)
        except ValidationError as e:
            print(f"Attempt {attempt + 1} failed: {e}")
    return None


for path in sorted(ADS_DIR.glob("*.txt")):
    text = path.read_text(encoding="utf-8")
    job = extract_job(text)
    print(f"\n--- {path.name} ---")
    print(job)


