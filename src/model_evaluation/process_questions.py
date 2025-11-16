from dotenv import load_dotenv
from openai import OpenAI

from pathlib import Path
import pandas as pd
import os
import time


BASE_DIR = Path(__file__).parent.parent.parent  # Project root
DATA_DIR = BASE_DIR / "data"
PROCESSED_DIR = DATA_DIR / "processed"
PROMPTS_DIR = BASE_DIR / "prompts"

load_dotenv(BASE_DIR / ".env")
client = OpenAI(api_key=os.environ["API_KEY"])

def get_template(question: str, alternatives: list[str], type: str, template: str):

    alternatives = "\n".join(
        f"Option {i+1}) {alt.strip()};"
        for i, alt in enumerate(alternatives)
        if isinstance(alt, str) and alt.strip() != ""
    )

    question = f"""
Question ({type}): {question}
Options:
{alternatives}
    """

    template = template + question

    return template



def send_to_openai(prompt: str):
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    return response.choices[0].message.content


def get_options(row):
    options = []
    for i in range(1, 16):
        col = f'answer_option_{i}'
        if col in row and row[col] != '':
            options.append(row[col])
    return options

if __name__ == "__main__":
    df = pd.read_excel(PROCESSED_DIR / 'result3.xlsx')
    df = df.fillna('')

    start_row = int(input('Enter start row (0-indexed): '))
    end_row = int(input('Enter end row (0-indexed, inclusive): '))
    prompt_index = int(input('Enter the prompt index (1, 2, 3, 4, 5): '))


    if end_row >= len(df):
        end_row = len(df) - 1
    if start_row < 0:
        start_row = 0


    with open(PROMPTS_DIR / f"prompt{prompt_index}.txt", "r") as file:
        template_content = file.read()
    try:
        start_time = time.time()
        for idx in range(start_row, end_row + 1):
            row_start_time = time.time()
            row = df.iloc[idx]
            question = row['question']
            alternatives = get_options(row)
            template = get_template(
                question,
                alternatives,
                type=row["question_type"],
                template=template_content
            )
            try:
                response = send_to_openai(template)
                df.at[idx, f'response{prompt_index}'] = response
                print(f'Processed row {idx} in {time.time() - row_start_time:.2f} seconds')
            except Exception as e:
                print(f'Error processing row {idx}: {e}')
                df.at[idx, f'response{prompt_index}'] = 'Error'

        print(f'Processed {end_row - start_row + 1} rows in {time.time() - start_time:.2f} seconds')
    except Exception as e:
        print(f"Erro! {e}")
    finally:
        df.to_excel(PROCESSED_DIR / 'merge_final_unique_with_responses.xlsx', index=False)

    print('Saved updated Excel file')
