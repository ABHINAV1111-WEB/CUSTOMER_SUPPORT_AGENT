# Customer Support Agent

A Python-based customer support agent that uses HuggingFace's T5 model to handle customer queries in banking domain. The agent provides automated responses for common banking queries using a combination of predefined FAQs and AI-powered responses.

## Features

- Pre-defined FAQ handling for common banking queries
- Local LLM integration using HuggingFace's FLAN-T5 model
- Account information lookup support
- Structured response schemas using Pydantic
- Interactive command-line interface

## Project Structure

```
19_CUSTOMER_SUPPORT_AGENT/
├── llm/
│   ├── __init__.py
│   └── hf_model.py         # HuggingFace model integration
├── schemas/
│   ├── account_schema.py   # Account information schemas
│   └── faq_schema.py       # FAQ response schemas
├── tools/
│   ├── account_tool.py     # Account-related functionality
│   └── faq_tool.py         # FAQ handling logic
├── main.py                 # Application entry point
└── requirements.txt        # Project dependencies
```

## Setup

1. Create a virtual environment:
```bash
python -m venv .env
```

2. Activate the virtual environment:
- Windows:
```powershell
.\.env\Scripts\Activate.ps1
```
- Linux/Mac:
```bash
source .env/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Dependencies

- transformers: HuggingFace Transformers library for NLP
- torch: PyTorch for deep learning
- pydantic: Data validation using Python type annotations

## Usage

1. Activate the virtual environment (if not already activated)

2. Run the application:
```bash
python main.py
```

3. Enter your query when prompted. The agent can handle queries about:
   - ATM PIN reset
   - Account opening
   - Net banking activation
   - Account information
   
4. Type 'exit' to quit the program

## Example Queries

```
Customer Query: How can I reset my ATM PIN?
Customer Query: I want to open a new account
Customer Query: How to activate net banking?
```

## Model Information

The project uses Google's FLAN-T5-small model for natural language processing. The model is automatically downloaded when you first run the application.

## Project Components

### LLM Module
- Uses HuggingFace's transformers library
- Implements text generation using FLAN-T5 model
- Handles tokenization and model inference

### Tools
- FAQ Tool: Handles frequently asked questions with predefined responses
- Account Tool: Manages account-related queries and information retrieval

### Schemas
- Pydantic models for structured data handling
- Ensures type safety and data validation

## Note

The model files (~308MB) will be downloaded on first run. Ensure you have a stable internet connection during the initial setup.

## Requirements

- Python 3.8 or higher
- Minimum 4GB RAM (recommended)
- Internet connection for initial model download