# ChatGPT-5 Nano Accuracy Assessment on Scrum Master Certification Questions

## Overview

This research repository evaluates the accuracy performance of **ChatGPT-5 Nano** (a lightweight variant of GPT-5) on Professional Scrum Master (PSM) certification questions. The study systematically tests the model's ability to answer Scrum-related questions using different prompting strategies and evaluates its performance against ground truth answers.

## Research Question

**How accurate is ChatGPT-5 Nano at answering Professional Scrum Master certification questions when using different prompting strategies?**

## Methodology

### Data Collection

- **Source**: Professional Scrum Master (PSM) certification questions from multiple practice simulators
- **Question Types**: Multiple choice, multi-select and True of False questions covering all Scrum topics
- **Dataset Size**: 1001 questions, 993 considered.

### Experimental Design

- **Model**: ChatGPT-5 Nano via OpenAI API
- **Prompting Strategies**: 5 different prompt templates (located in `prompts/` directory)

  - **Prompt 1**: _Zero-shot (baseline)_.
    This configuration presented only the question and its alternatives, requesting a concise final explanation to its answer.  
    Rationale: to measure the model’s raw factual recall and internalized understanding of Scrum concepts, without any contextual priming or reasoning scaffolds.  
    It serves as the baseline for evaluating whether structured prompting actually improves normative accuracy.

  - **Prompt 2**: _Brief Explanation (safe CoT)._
    This prompt requested a high-level, two- to three-step justification before stating the final answer, avoiding the full chain-of-thought reasoning that could leak internal deliberations. Rationale: to evaluate whether limited self-explanation improves factual correctness and reduces shallow or intuitive errors.  
    The prompt explicitly instructed the model to produce a short `brief\_explanation` array and a final `answer` field.

  - **Prompt 3**: _With-Source Citation_. This strategy extended the previous one by requiring that each response cite a specific section, term, or phrase from the Scrum Guide (2020) used as justification. Rationale: to test whether grounding in normative sources constrains model reasoning, reducing hallucinations and aligning answers with official definitions. The output schema included a mandatory `reference` field summarizing the cited section.

### Evaluation Metrics

- **Accuracy**: Credit attributed to each question answer [0-100]
- **Comment**: Qualitative test denoted by the authors

## Repository Structure

```
paper_scrum/
├── README.md                    # This file
├── DATA_README.md              # Detailed data structure documentation
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore patterns
├── CITATION.cff               # Citation information
├── LICENSE                    # License information
├── .env                       # Your environment variables (API keys)
├── .env.example               # Environment template
├── prompts/                   # Prompt templates
│   ├── prompt1.txt            # Zero-shot prompt
│   ├── prompt2.txt            # Add brief_explanation prompt
│   ├── prompt3.txt            # With citation prompt
├── data/
│   ├── raw/                   # Original Excel files from PSM simulators
│   ├── processed/             # Cleaned and merged datasets
├── src/                       # Source code
│   ├── data_processing/       # Data cleaning and preparation scripts
│   ├── model_evaluation/      # Accuracy calculation and model testing
├── outputs/
│   └── plots/                 # Generated visualizations
├── notebooks/                 # Jupyter notebooks for analysis
└── venv/                      # Your python virtual environment
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- OpenAI API key with access to ChatGPT-5 Nano

### Installation

1. **Clone the repository**

   ```bash
   git clone [repository-url]
   cd paper_scrum
   ```

2. **Create virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

### Usage

#### Running the evaluation

1. **Process questions with different prompts**

   ```python
   python src/model_evaluation/process_questions.py
   ```

2. **Calculate accuracy**

   ```python
   python src/model_evaluation/calculate_accuracy.py
   ```

3. **Generate visualizations**
   Use the notebooks [plot1](./notebooks/plot.ipynb) and [plot2](./notebooks/plot2.ipynb)

## Data Description

For detailed information about data formats, file structures, and organization, see [DATA_README.md](DATA_README.md).

### Raw Data (`data/raw/`)

- Excel files from various PSM practice simulators
- Contains questions, options, and correct answers
- Format: Excel (.xlsx) files with standardized column structure

### Processed Data (`data/processed/`)

- Cleaned and merged datasets
- Standardized format for analysis
- Includes question categorization by Scrum topic

## Results

### Key Findings

- **Best Performing Prompt**: Prompt 3 achieved the highest accuracy

### Visualizations

Generated plots are available in the `outputs/plots/` directory:

- Topic-wise accuracy breakdowns
- Overall acurracy

## Contributing

This is a research repository. For questions or suggestions:

1. **Issues**: Use GitHub Issues for bug reports or feature requests
2. **Discussions**: Use GitHub Discussions for research-related questions
3. **Pull Requests**: Welcome for code improvements and additional analysis

## Citation

If you use this research or code in your work, please cite:

```bibtex
@misc{scrum_gpt5_nano_accuracy,
   title={Accuracy Assessment of ChatGPT-5 Nano on Scrum Master Certification Questions},
   author  = {João G. Paiva and Danyllo W. Albuquerque and Mirko Perkusich},
   year    = {2025},
   note    = {Available at GitHub repository.},
   url     = {https://github.com/Ilusinusmate/paper_scrum},
   urldate = {2025-11-11}
}
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Authors

- **[Danyllo Wagner Albuquerque](https://www.linkedin.com/in/danyllo-albuquerque-63a620125/)**
- **[Mirko Perkusich](https://www.linkedin.com/in/mirkoperkusich/)**
- **[João Gabriel Salvador Paiva](https://www.linkedin.com/in/joao-gabriel-salvador-paiva-805283286/)**
- **[Rohit Gheyi](https://www.linkedin.com/in/rohit-gheyi-75850361)**
- **[Kyller Gorgônio](https://www.linkedin.com/in/kyller-gorgonio-44222822/)**

## Acknowledgments

- Professional Scrum Master certification content creators
- OpenAI for providing access to ChatGPT-5 Nano
- Scrum.org for maintaining the official Scrum Guide

## Disclaimer

This research is conducted for academic purposes. The results reflect the performance of ChatGPT-5 Nano at the time of the study and may not represent current model capabilities.
