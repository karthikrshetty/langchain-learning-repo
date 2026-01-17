# LangChain + Ollama with Mistral

Practical examples and experiments using LangChain with Ollama's Mistral model running locally.

## About

This repository contains code examples exploring LangChain concepts and patterns using Ollama for local LLM inference.

## Setup

### Prerequisites
- Python 3.8+
- Ollama installed locally
- Mistral model pulled in Ollama

### Installation

```bash
# Clone the repository
git clone https://github.com/karthikrshetty/langchain-learning-repo.git
cd langchain-ollama

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Ollama Setup

```bash
# Install Ollama from https://ollama.ai

# Pull the Mistral model
ollama pull mistral

# Verify it's running
ollama list
```

## Repository Structure

```
.
├── connect_ollama.py              # Ollama connection setup
├── 01-quickstart/
│   ├── basic.py                   # Basic LangChain usage
│   ├── prompt_templates.py        # Prompt template basics
│   ├── llmchain.py                # LLM chain examples
│   ├── memory.py                  # Conversation memory
│   └── agent.py                   # Agent implementation
├── 02-prompt-templates/
│   ├── basic.py                   # Basic prompt templates
│   ├── few_shot_prompt_template.py    # Few-shot learning prompts
│   └── length_based_example_selector.py   # Dynamic example selection
├── requirements.txt
└── README.md
```

## Usage

Start with the quickstart examples to understand core concepts:

```bash
# Test Ollama connection
python connect_ollama.py

# Run quickstart examples
python 01-quickstart/basic.py
```

Then explore advanced prompt template techniques:

```bash
python 02-prompt-templates/few_shot_prompt_template.py
```

## Reference

This work is based on the [LangChain Documentation](https://langchain-doc.readthedocs.io/en/latest/index.html).
