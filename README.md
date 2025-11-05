# Hugging Face Local Model Tester

A Python project for testing and running Hugging Face models locally, with a focus on simplified model loading and execution.

## Project Overview

This project provides a lightweight framework for running Hugging Face transformer models locally. It includes utilities to simplify model path resolution and example scripts demonstrating how to use various pre-trained models for specific tasks like sentiment analysis.

## Features

- Local loading of pre-downloaded Hugging Face models
- Simplified model path resolution with utility classes
- Example scripts for common NLP tasks
- Virtual environment setup using uv package manager

## Project Structure

```
├── .venv/               # Python virtual environment
├── sentiment_analysis_demo.py  # Sentiment analysis example
├── utils.py             # Utility classes (e.g., model path resolution)
├── pyproject.toml       # Project configuration
└── uv.lock              # Dependency lock file
```

## Installation

### Prerequisites
- Python 3.12 or higher
- uv package manager

### Setup Instructions

1. Clone or download this repository to your local machine

2. Install dependencies using uv:

```bash
uv sync
```

3. Ensure you have pre-downloaded Hugging Face models in the following directory structure:

```
F:/Repos/huggingface/models/  # Default model storage location
└── model-name/               # Replace with actual model names
    ├── config.json
    ├── model.safetensors
    └── tokenizer.json
```

## Usage

### Sentiment Analysis Demo

The project includes a demo script that performs sentiment analysis using the multilingual BERT model:

```bash
python sentiment_analysis_demo.py
```

This script will analyze the sentiment of two example texts (one in English and one in Chinese) and print the results to the console.

### Customizing Model Paths

You can modify the `ModelPath` class in `utils.py` to change the base directory for model storage:

```python
class ModelPath:
    @staticmethod
    def resolve(model_path: str) -> str:
        return "your/custom/path/" + model_path
```

## Adding New Models

To test additional Hugging Face models:

1. Download the model files to your local storage
2. Create a new script similar to `sentiment_analysis_demo.py`
3. Use the `ModelPath.resolve()` method to load your model

## Dependencies

Key dependencies include:
- transformers (4.46.3)
- torch (2.9.0)
- tokenizers (0.20.3)
- huggingface_hub (0.36.0)
- numpy (2.2.6)

For a complete list of dependencies, refer to the `pyproject.toml` and `uv.lock` files.

## License

This project is open-source and available for personal and educational use.

## Acknowledgments

- Hugging Face for providing the transformer models and libraries
- The developers of the BERT model and other pre-trained models used in this project
- uv package manager for efficient dependency management