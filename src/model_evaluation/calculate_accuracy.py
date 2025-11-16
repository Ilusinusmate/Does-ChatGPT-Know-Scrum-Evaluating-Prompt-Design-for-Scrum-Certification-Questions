import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent  # Project root
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Read the Excel file with responses
def apply_acurracy(prompt_index: str):
    df = pd.read_excel(PROCESSED_DIR / 'calculated_accuracy.xlsx')
    df = df.fillna('')

    def calculate_accuracy(row):
        response = row.get(f'response{prompt_index}', '')
        correct_answer = row.get('correct_answers', '')
        
        if not response:
            return "Error"
        
        try:
            # Parse the JSON response
            resp_json = json.loads(response)
            predicted = resp_json.get('CorrectOption') or resp_json.get('CorrectOptions')
            if predicted == None:
                return "Error"
        except (json.JSONDecodeError, TypeError):
            return "Error"
        
        # Handle correct_answer as string or list
        if isinstance(correct_answer, str):
            correct_list = [ans.strip() for ans in correct_answer.split(',')]
        else:
            correct_list = [str(correct_answer).strip()]

        if not isinstance(predicted, list):
            predicted = [str(predicted)]


        # Check if predicted is in correct answers
        correct_count = sum(1 for ans in predicted if ans in correct_list)
        return int(correct_count / len(correct_list) * 100)

    # Apply the function to each row
    df[f'accuracy{prompt_index}'] = df.apply(calculate_accuracy, axis=1)

    # Save the updated Excel
    df.to_excel(PROCESSED_DIR / 'calculated_accuracy.xlsx', index=False)
    print('Saved updated Excel file with accuracy column')

file_path = ""
df = pd.read_excel(file_path)
df.to_excel(PROCESSED_DIR / 'calculated_accuracy.xlsx', index=False)

apply_acurracy("")
apply_acurracy("2")
apply_acurracy("3")
apply_acurracy("4")
apply_acurracy("4.1")
apply_acurracy("4.2")
apply_acurracy("5")
