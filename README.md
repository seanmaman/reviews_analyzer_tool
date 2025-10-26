# Customer Review Analyzer & Support Assistant

An AI-powered tool for analyzing customer product reviews and generating professional support responses using LangChain Expression Language (LCEL) and Ollama.

## Features

- **Sentiment Analysis**: Automatically classify reviews as positive, negative, or neutral
- **Key Points Extraction**: Summarize reviews into 3-5 bullet points
- **Customer Support Response Generation**: Create professional, empathetic responses
- **Single Review Processing**: Analyze individual reviews with optional product names
- **Batch CSV Processing**: Process multiple reviews at once from CSV files
- **LCEL Implementation**: Uses modern LangChain Expression Language for efficient processing

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure Ollama is running locally (default: http://localhost:11434)

3. Configure the model in `config.py` or via environment variables:
```bash
export OLLAMA_MODEL="qwen3:8b"  # or your preferred model
export OLLAMA_BASE_URL="http://localhost:11434"
export GRADIO_PORT="7860"
```

## Usage

### Running the Application

```bash
python main.py
```

Or directly:
```bash
python gradio_app.py
```

The application will launch on `http://localhost:7860`

### Single Review Analysis

1. Navigate to the "Single Review" tab
2. Optionally enter a product name for context
3. Enter the customer review
4. Click "Analyze Review" to get:
   - Sentiment classification
   - Key points summary
   - Professional customer support response

### Batch CSV Processing

1. Navigate to the "Batch Processing (CSV)" tab
2. Prepare a CSV file with columns:
   - `product_name` (optional): Product names
   - `review`: Customer review text
3. Upload the CSV file
4. Specify column names if different from defaults
5. Click "Process CSV" to analyze all reviews

### CSV Format Example

```csv
product_name,review
"Wireless Headphones","Amazing sound quality! Battery lasts all day."
"Smart Watch","Stopped working after 2 weeks. Very disappointed."
"Laptop Stand","Good product but assembly instructions were confusing."
```

## Sample Data

A `sample_reviews.csv` file is included for testing the batch processing feature.

## Architecture

- **LCEL Chains**: Uses LangChain Expression Language for efficient pipeline processing
- **Modular Design**: Separated into distinct modules for prompts, chains, and UI
- **Flexible Input**: Supports both single reviews and batch processing
- **Context-Aware**: Can process reviews with or without product names

## File Structure

```
.
├── main.py                 # Main application entry point
├── gradio_app.py          # Gradio UI implementation
├── chains.py              # LCEL chain definitions
├── prompt_templates.py    # Prompt templates for LLM
├── llm.py                 # LLM configuration
├── config.py              # Application configuration
├── requirements.txt       # Python dependencies
├── sample_reviews.csv     # Sample data for testing
└── README.md             # This file
```

## Use Cases

- **Customer Support Teams**: Quickly generate professional responses
- **Product Managers**: Analyze sentiment trends across products
- **Quality Assurance**: Identify common product issues
- **Marketing Teams**: Understand customer satisfaction levels

## Requirements

- Python 3.8+
- Ollama running locally
- Required Python packages (see requirements.txt)

## License

MIT License

## Contributing

Feel free to submit issues and enhancement requests!