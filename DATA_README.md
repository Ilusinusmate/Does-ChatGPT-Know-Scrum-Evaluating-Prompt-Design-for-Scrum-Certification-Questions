# Data Structure Documentation

This document describes the organization and format of data files used in the ChatGPT-5 Nano accuracy assessment research.

## Directory Structure

```
data/
├── raw/                    # Original, unmodified data from PSM simulators
├── processed/             # Cleaned and merged datasets
└── evaluation/            # Model responses and accuracy calculations

outputs/
└── plots/                 # Generated visualizations and charts

prompts/                   # Prompt templates for different strategies
notebooks/                 # Jupyter notebooks for analysis
src/                       # Source code organized by functionality
```

## Data Formats

### Raw Data (`data/raw/`)
- **Format**: Excel (.xlsx) files
- **Source**: Professional Scrum Master practice simulators
- **Content**: Original questions with answer options and correct answers

**Column Structure** (standardized):
- `question`: The PSM question text
- `question_type`: "single" (multiple choice) or "multiple" (multi-select)
- `correct_answers`: Correct answer(s) - comma-separated for multi-select
- `answer_option_1` through `answer_option_15`: Available answer choices
- `subject`: The subject of the question
- `response1`, `response2`, etc.: Model responses for each prompt strategy
- `accuracy1`, `accuracy2`, etc.: Calculated accuracy scores (0-100)
- `origin`: The origin file of the question on [data/raw/](data/raw/)
- `domain`: Where the question is available (Mostly "Udemy")

### Processed Data (`data/processed/`)
- **Format**: Excel (.xlsx) files
- **Content**: Cleaned datasets ready for model evaluation

**Key Files**:
- `final_result.xlsx`: Final merged dataset with all questions answered and evaluated, with subjects already classified
- `cleaned_data.xlsx`: Final dataset with more user friendly display




**Response Format**:
Model responses are stored as JSON strings in the format:
```json
{
  "CorrectOption": "1",
  "explication": "Explanation of the reasoning"
}
```
or for multi-select:
```json
{
  "CorrectOptions": ["1", "3"],
  "explication": "Explanation of the reasoning"
}
```

## Prompt Templates (`prompts/`)

Five different prompting strategies tested:

1. **prompt1.txt**: Basic Scrum expert prompt with JSON output
2. **prompt2.txt**: Enhanced context and formatting
3. **prompt3.txt**: Step-by-step reasoning requirements

## Outputs and Visualizations (`outputs/plots/`)

Generated visualizations include:
- Topic-wise accuracy breakdowns (14 Scrum topics)
- Error analysis charts
- Response quality assessments
- Comparative performance across prompt strategies

**Plot Types**:
- Bar charts showing accuracy by Scrum topic


## Notebooks (`notebooks/`)

Jupyter notebooks for detailed analysis:
- `plot.ipynb`: Main plotting and visualization notebook

### Data Integrity
- All Excel files use consistent column naming
- Missing values are filled with empty strings
- Accuracy calculations handle both single and multi-select questions
- Error responses are marked and tracked separately

### Version Control
- Raw data files are preserved in original format
- Results are reproducible with provided scripts
