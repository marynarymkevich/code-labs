from pathlib import Path
from typing import Literal
import ollama
from pydantic import BaseModel, ValidationError
import csv

MODEL = "llama3.2"
ADS_DIR = Path(__file__).parent / "job_ads"
DATA = Path(__file__).parent
LABELS_FILE = DATA / "job_labels.csv"


class JobAd(BaseModel):
    title: str
    company: str
    level: Literal["junior", "mid", "senior", "unknown"]
    remote: Literal["remote", "hybrid", "on-site", "unknown"]
    must_have: list[str]
    nice_to_have: list[str]
    salary: str | None
    deadline: str | None


PROMPTS = {
    "v1": "Extract job details from this ad:\n\n{text}",
    "v2": (
        "Extract job details from this ad.\n"
        "For must_have list only short, concrete technical skills or tools "
        "(e.g. 'Python', 'SQL', 'Docker'). Do not include full sentences or soft skills.\n\n"
        "{text}"
    ),
    "v3": (
        "Extract job details from this ad.\n"
        "For must_have, list short skill names (e.g. 'Python', 'SQL', 'English') "
        "without full sentences or personality traits.\n"
        "For level: use 'junior' for entry-level, intern, or 0-2 years of experience; "
        "'mid' for 2-5 years; 'senior' for 5+ years; 'unknown' if not stated.\n\n"
        "{text}"
    ),
    "v4": (
        "Extract job details from this ad.\n"
        "For must_have list short skill names (e.g. 'Python', 'SQL', 'English') "
        "without full sentences or personality traits.\n"
        "For level: use 'junior' only if explicitly stated as junior, entry-level, intern, or 0-2 years; "
        "'mid' for 2-5 years; 'senior' for 5+ years. "
        "If level or years of experience are not mentioned, return 'unknown', do not guess.\n\n"
        "{text}"
    ),
}

ACTIVE_PROMPT = "v4"

def extract_job(text: str) -> JobAd | None:
    prompt = PROMPTS[ACTIVE_PROMPT].format(text=text)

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


# Compare with job_labels.csv
total_level = total_remote = total_found = total_expected = 0

with open(LABELS_FILE, encoding="utf-8") as f:
    for row in csv.DictReader(f):
        text = (ADS_DIR / row["file"]).read_text(encoding="utf-8")
        job = extract_job(text)
        if not job:
            print(f"{row['file']}: FAILED")
            continue

        level_ok = job.level == row["level"].strip()
        remote_ok = job.remote == row["remote"].strip()
        total_level += level_ok
        total_remote += remote_ok

        model_skills = []
        for s in job.must_have:
            model_skills.append(s.strip().lower())

        expected_skills = []
        for s in row["must_have"].split(";"):
            if s.strip():
                expected_skills.append(s.strip().lower())
        
        found = 0
        for s in expected_skills:
            if s in model_skills:
                found += 1

        total_found += found
        total_expected += len(expected_skills)

        print(
            f"\n{row['file']} | level: {level_ok} ({job.level}/{row['level']}) | "
            f"remote: {remote_ok} ({job.remote}/{row['remote']}) | "
            f"must_have: {found}/{len(expected_skills)}"
        )

print(f"\nTOTAL | level: {total_level}/10 | remote: {total_remote}/10 | must_have: {total_found}/{total_expected}")