# FAQ Generation System

A comprehensive NLP-powered system for automatically generating Frequently Asked Questions (FAQs) from documents such as manuals, documentation, and other text sources.

## Features

- **Multi-format Support**: Process PDF, DOCX, HTML, and TXT files
- **Advanced NLP**: Uses spaCy for semantic analysis and Transformers for question generation
- **Intelligent Filtering**: Ranks and filters FAQs based on quality scores
- **Duplicate Removal**: Automatically removes similar or duplicate questions
- **Multiple Output Formats**: Export FAQs as JSON or readable text files
- **Batch Processing**: Process multiple documents simultaneously
- **Customizable Configuration**: Fine-tune generation parameters

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd NLP_project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download spaCy model:
```bash
python -m spacy download en_core_web_sm
```

## Quick Start

### Command Line Usage

Generate FAQs from a single document:
```bash
python main.py examples/sample_manual.txt -o my_faqs.json
```

Process all documents in a directory:
```bash
python main.py documents/ -o all_faqs.txt --format txt
```

Customize generation parameters:
```bash
python main.py manual.pdf -n 15 --min-quality 0.6 --stats
```

### Programmatic Usage

```python
from src.faq_generator import FAQGenerator

# Initialize with custom configuration
config = {
    'max_faqs': 20,
    'min_quality_score': 0.5,
    'question_model': 'valhalla/t5-small-qg-prepend'
}

faq_generator = FAQGenerator(config)

# Generate FAQs from a document
result = faq_generator.generate_faqs('path/to/document.pdf')

# Save results
faq_generator.save_faqs(result, 'output.json', 'json')

# Get statistics
stats = faq_generator.get_summary_stats(result)
print(f"Generated {stats['total_faqs']} FAQs")
```

## Architecture

The system consists of four main components:

### 1. Document Processor (`document_processor.py`)
- Extracts text from various file formats (PDF, DOCX, HTML, TXT)
- Cleans and normalizes text content
- Splits text into sentences

### 2. Sentence Analyzer (`sentence_analyzer.py`)
- Performs semantic analysis using spaCy
- Extracts named entities and key phrases
- Identifies sentences with high FAQ potential
- Removes duplicate sentences using TF-IDF similarity

### 3. Question Generator (`question_generator.py`)
- Uses Transformer models for question generation
- Implements quality scoring for Q&A pairs
- Provides fallback rule-based generation

### 4. FAQ Generator (`faq_generator.py`)
- Orchestrates the entire pipeline
- Handles batch processing of multiple documents
- Provides configuration management
- Exports results in multiple formats

## Configuration Options

| Parameter | Default | Description |
|-----------|---------|-------------|
| `max_faqs` | 20 | Maximum number of FAQs to generate |
| `min_sentence_length` | 10 | Minimum sentence length (words) |
| `max_sentence_length` | 100 | Maximum sentence length (words) |
| `duplicate_threshold` | 0.8 | Similarity threshold for duplicate removal |
| `min_quality_score` | 0.5 | Minimum quality score for FAQs |
| `question_model` | 'valhalla/t5-small-qg-prepend' | Question generation model |
| `include_metadata` | True | Include metadata in output |

## Command Line Options

```
usage: main.py [-h] [-o OUTPUT] [-f {json,txt}] [-n NUM_FAQS] [--min-quality MIN_QUALITY]
               [--model MODEL] [--stats] input

Generate FAQs from documents using NLP techniques

positional arguments:
  input                 Input file path or directory containing documents

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output file path (default: generated_faqs.json)
  -f {json,txt}, --format {json,txt}
                        Output format (default: json)
  -n NUM_FAQS, --num-faqs NUM_FAQS
                        Maximum number of FAQs to generate (default: 20)
  --min-quality MIN_QUALITY
                        Minimum quality score for FAQs (default: 0.5)
  --model MODEL         Question generation model (default: valhalla/t5-small-qg-prepend)
  --stats               Display summary statistics after generation
```

## Examples

The `example_usage.py` script demonstrates various usage patterns:

1. **Single Document Processing**: Basic FAQ generation from one file
2. **Custom Configuration**: Using custom parameters for better results
3. **Text Format Output**: Generating human-readable FAQ files
4. **Step-by-Step Processing**: Manual control over each processing stage

Run the examples:
```bash
python example_usage.py
```

## Output Formats

### JSON Format
```json
{
  "source_file": "manual.pdf",
  "total_sentences": 150,
  "faqs_generated": 15,
  "generation_timestamp": "2024-01-15T10:30:00",
  "faqs": [
    {
      "question": "What is the Smart Home Automation System?",
      "answer": "The Smart Home Automation System is designed to make your life easier by automating various household tasks.",
      "quality_score": 0.85,
      "faq_score": 0.92,
      "entities": {...},
      "key_phrases": [...]
    }
  ]
}
```

### Text Format
```
Generated FAQs
==================================================
Source: manual.pdf
Generated: 2024-01-15T10:30:00
Total FAQs: 15

1. Q: What is the Smart Home Automation System?
   A: The Smart Home Automation System is designed to make your life easier by automating various household tasks.
   Quality: 0.85
```

## Performance Tips

1. **GPU Acceleration**: The system automatically uses GPU if available for faster processing
2. **Model Selection**: Smaller models (t5-small) are faster but may produce lower quality questions
3. **Batch Processing**: Process multiple documents at once for better efficiency
4. **Quality Threshold**: Adjust `min_quality_score` to balance quantity vs. quality

## Requirements

- Python 3.7+
- PyTorch
- Transformers
- spaCy
- NLTK
- scikit-learn
- sentence-transformers
- Additional dependencies listed in `requirements.txt`

## Limitations

- Question quality depends on the input document quality
- May require fine-tuning for specialized domains
- Processing time varies with document size and model choice
- Some document formats may have extraction limitations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
1. Check the examples and documentation
2. Review the configuration options
3. Create an issue with details about your use case
