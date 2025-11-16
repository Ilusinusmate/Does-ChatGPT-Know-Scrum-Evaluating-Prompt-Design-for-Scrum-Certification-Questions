from dotenv import load_dotenv
from openai import OpenAI

from pathlib import Path
import pandas as pd
import os
import time
import logging

BASE_DIR = Path(__file__).parent
PROMPTS_DIR = BASE_DIR.parent

load_dotenv(BASE_DIR / ".env")
client = OpenAI(api_key=os.environ["API_KEY"])

def get_prompt(question, *alternatives, model="gpt-4o-mini", max_retries=3, retry_delay=2):
    # build prompt text from question and provided alternatives (skip empty/NaN)
    alt_lines = []
    for i, a in enumerate(alternatives, start=1):
        if a is None or (isinstance(a, float) and pd.isna(a)):
            continue
        text = str(a).strip()
        if text:
            alt_lines.append(f"{i}. {text}")
    prompt_text = (
        "You are an assistant that must classify a multiple-choice question (and its alternatives) "
        "into exactly one of the following Subjects:\n"
        "Done, Coaching and Mentoring, Artifacts, Self-Managing Teams, Facilitation, Scrum Team, Events, "
        "Stakeholders & Customers, Product Backlog Management, Product Value, Empiricism, "
        "Forecasting and Release Planning, Scrum Values.\n\n"
        "Instructions: Read the Question and Alternatives and RETURN ONLY ONE of the Subjects above. "
        "Do not add any explanation, punctuation, numbering, or extra text—only the single subject name, "
        "matching the spelling and capitalization exactly as listed. If more than one could apply, pick the most relevant.\n\n"
        f"Question:\n{question}\n\n"
    )
    if alt_lines:
        prompt_text += "Alternatives:\n" + "\n".join(alt_lines) + "\n\n"
    prompt_text += "Subject:"

    # call OpenAI with simple retry/backoff
    for attempt in range(1, max_retries + 1):
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt_text}],
                temperature=0.0,
                max_tokens=64,
            )
            # extract text
            text = resp.choices[0].message.content.strip()
            return text
        except Exception as e:
            if attempt == max_retries:
                raise
            time.sleep(retry_delay * attempt)


# load Excel
xlsx_path = BASE_DIR / "merged_responses12.xlsx"
df = pd.read_excel(xlsx_path)

# ensure subject column exists
df["subject"] = ""

# compose and call per-row
try:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")

    alt_cols = [f"answer_option_{i}" for i in range(1, 16)]
    total_start = time.perf_counter()
    processed = 0

    for idx, row in df.iterrows():
        row_start = time.perf_counter()
        question = row.get("question", "")
        alts = [row.get(col, "") for col in alt_cols]
        try:
            subject = get_prompt(question, *alts)
        except Exception as e:
            subject = ""
            logging.warning("Row %s: error while getting subject: %s", idx, str(e))
        df.at[idx, "subject"] = subject
        row_elapsed = time.perf_counter() - row_start
        logging.info("Row %s: subject=%r elapsed=%.3fs", idx, subject, row_elapsed)
        processed += 1

    total_elapsed = time.perf_counter() - total_start
    logging.info("Processed %d rows in %.3fs", processed, total_elapsed)
except Exception as e:
    logging.exception("Processing failed: %s", str(e))
finally:
    out_path = BASE_DIR / "merged_reponses12_with_subject.xlsx"
    df.to_excel(out_path, index=False)
    try:
        logging.info("Saved output to %s", out_path)
    except Exception:
        pass