# AI File Generator

A Python CLI tool that uses your local AI model (like Qwen via Ollama) to generate files based on natural language prompts.

## Features

- 🤖 Uses your locally installed AI models (Qwen, Phi, Llama, etc.)
- 📝 Generates multiple files with appropriate content
- 🔍 Dry-run mode to preview what will be created
- ✅ Confirmation before file creation
- 🎨 Clean, professional CLI interface
- 📊 Detailed file generation summary

## Prerequisites

1. **Python 3.7+** (you have Python 3.12.3)
2. **Ollama** installed and running
3. **AI model** downloaded (e.g., qwen2.5-coder:7b)

## Installation

1. Clone or download this repository
2. Make the script executable:
   ```bash
   chmod +x ai_file_generator.py
   ```

3. Ensure Ollama is installed and running:
   ```bash
   # Install Ollama (if not already installed)
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # Pull a model (if not already downloaded)
   ollama pull qwen2.5-coder:7b
   ```

## Usage

### Basic Usage

```bash
# Generate a portfolio website
./ai_file_generator.py "Make a portfolio with HTML, CSS, JS"

# Create a Python data analysis script
./ai_file_generator.py "Create a Python script that analyzes CSV data with pandas"

# Build a React todo app
./ai_file_generator.py "Build a todo app with React and local storage"
```

### Advanced Options

```bash
# Use a different model
./ai_file_generator.py --model phi3:mini "Create a simple web server"

# Preview what would be generated (dry run)
./ai_file_generator.py --dry-run "Make a portfolio with HTML, CSS, JS"

# List available models
./ai_file_generator.py --list-models
```

### Help

```bash
./ai_file_generator.py --help
```

## Examples

### Example 1: Portfolio Website
```bash
./ai_file_generator.py "Make a portfolio with HTML, CSS, JS"
```

This might generate:
- `index.html` - Main portfolio page
- `style.css` - Styling
- `script.js` - Interactive elements
- `README.md` - Project documentation

### Example 2: Python Script
```bash
./ai_file_generator.py "Create a Python script that reads CSV files and generates summary statistics"
```

This might generate:
- `csv_analyzer.py` - Main script
- `sample_data.csv` - Sample data file
- `requirements.txt` - Dependencies

### Example 3: Web API
```bash
./ai_file_generator.py "Build a REST API with Flask that serves user data"
```

This might generate:
- `app.py` - Flask application
- `models.py` - Data models
- `requirements.txt` - Dependencies
- `README.md` - API documentation

## How It Works

1. You provide a natural language prompt
2. The tool sends your prompt to your local AI model via Ollama
3. The AI analyzes your request and generates appropriate file structures
4. The tool parses the AI's JSON response
5. Files are created in your current directory with the generated content

## Safety Features

- ✅ Confirmation required before file creation
- ✅ Overwrite protection for existing files
- ✅ Dry-run mode for previewing
- ✅ Clear error handling and messages

## Available Models

Check what models you have installed:
```bash
./ai_file_generator.py --list-models
```

Or manually:
```bash
ollama list
```

Popular coding models:
- `qwen2.5-coder:7b` - Excellent for code generation
- `deepseek-coder:6.7b` - Great for programming tasks
- `phi3:mini` - Lightweight and fast
- `llama3.1:8b` - General purpose

## Troubleshooting

### Model not found
```bash
# Pull the model
ollama pull qwen2.5-coder:7b
```

### Ollama not running
```bash
# Start Ollama service
ollama serve
```

### Permission denied
```bash
chmod +x ai_file_generator.py
```

### AI response parsing error
Try rephrasing your prompt to be more specific about what files you want.

## Contributing

This tool follows the Recruiter-Safe Contribution Principle - all commits reflect genuine, explainable work.

## License

MIT License - feel free to use and modify.