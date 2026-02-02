#!/usr/bin/env python3
"""
AI File Generator - Final Version
"""

import argparse
import json
import os
import subprocess
import sys
import re


def banner():
    print(r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                 AI FILE GENERATOR v1.0                       ║
    ║                 Local AI • Instant Results                   ║
    ╚══════════════════════════════════════════════════════════════╝
    """)


def ollama_request(prompt: str, model: str = "qwen2.5-coder:7b") -> str:
    """Make request to Ollama with proper formatting"""
    try:
        # Use timeout to prevent hanging
        result = subprocess.run([
            "timeout", "45",
            "ollama", "run", model,
            prompt
        ], capture_output=True, text=True, timeout=50)
        
        if result.returncode != 0:
            if result.returncode == 124:
                raise Exception("Timeout - model took too long")
            else:
                raise Exception(f"Ollama error: {result.stderr}")
        
        return result.stdout.strip()
        
    except subprocess.TimeoutExpired:
        raise Exception("Process timeout")
    except Exception as e:
        raise Exception(f"Request failed: {e}")


def parse_json_response(response: str) -> dict:
    """Extract JSON from AI response"""
    # Method 1: Direct parse
    try:
        return json.loads(response)
    except:
        pass
    
    # Method 2: Extract from code blocks
    patterns = [
        r'```json\s*({.*?})\s*```',
        r'```(?:\w*)\s*({.*?})\s*```',
        r'({[^{}]*(?:{[^{}]*}[^{}]*)*})'
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, response, re.DOTALL)
        for match in matches:
            try:
                # Handle group matches
                json_str = match if isinstance(match, str) else match[0] if match else None
                if json_str:
                    return json.loads(json_str)
            except:
                continue
    
    raise Exception("Could not extract JSON from response")


def generate_portfolio():
    """Pre-made portfolio template"""
    return {
        "files": [
            {
                "name": "index.html",
                "content": """<!DOCTYPE html>
<html>
<head>
    <title>My Portfolio</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>My Portfolio</h1>
        <nav>
            <a href="#about">About</a>
            <a href="#projects">Projects</a>
        </nav>
    </header>
    <main>
        <section id="about">
            <h2>About Me</h2>
            <p>Professional developer passionate about creating amazing things.</p>
        </section>
        <section id="projects">
            <h2>Projects</h2>
            <div class="project">
                <h3>Project 1</h3>
                <p>Coming soon...</p>
            </div>
        </section>
    </main>
    <script src="script.js"></script>
</body>
</html>""",
                "description": "Main portfolio page"
            },
            {
                "name": "style.css",
                "content": """body {
    font-family: Arial, sans-serif;
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
}

header {
    background: #2c3e50;
    color: white;
    padding: 1rem;
    margin-bottom: 2rem;
}

nav a {
    color: white;
    margin-right: 1rem;
    text-decoration: none;
}

section {
    margin-bottom: 2rem;
    padding: 1rem;
    background: #f8f9fa;
    border-radius: 5px;
}""",
                "description": "Portfolio styling"
            },
            {
                "name": "script.js",
                "content": """// Portfolio interactivity
console.log('Portfolio loaded!');

// Smooth scrolling
document.querySelectorAll('nav a').forEach(link => {
    link.addEventListener('click', e => {
        e.preventDefault();
        const target = document.querySelector(link.getAttribute('href'));
        target?.scrollIntoView({behavior: 'smooth'});
    });
});""",
                "description": "Interactive features"
            }
        ],
        "instructions": "Open index.html in your browser"
    }


def generate_python_csv():
    """Pre-made Python CSV analyzer"""
    return {
        "files": [
            {
                "name": "analyzer.py",
                "content": '''#!/usr/bin/env python3
"""
CSV Data Analyzer
"""

import csv
import sys
from collections import Counter

def analyze_csv(filename):
    """Analyze CSV file"""
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            data = list(reader)
            
        if not data:
            print("No data found")
            return
            
        print(f"Total rows: {len(data)}")
        print(f"Columns: {list(data[0].keys())}")
        print("\\nFirst row:")
        for k, v in data[0].items():
            print(f"  {k}: {v}")
            
    except FileNotFoundError:
        print(f"File {filename} not found")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyzer.py <file.csv>")
        sys.exit(1)
    analyze_csv(sys.argv[1])''',
                "description": "CSV analysis script"
            },
            {
                "name": "data.csv",
                "content": """name,age,city
Alice,25,New York
Bob,30,LA
Charlie,35,Chicago""",
                "description": "Sample data"
            }
        ],
        "instructions": "Run: python analyzer.py data.csv"
    }


def ai_generate(prompt: str, model: str) -> dict:
    """Generate files using AI"""
    print("🤖 Asking AI to create files...")
    
    ai_prompt = f'''Create files for: "{prompt}"

Respond ONLY with this exact JSON format:
{{
  "files": [
    {{
      "name": "filename.ext",
      "content": "file content",
      "description": "description"
    }}
  ],
  "instructions": "how to use"
}}

Rules:
- Keep response under 400 tokens
- Use single quotes in content
- Escape double quotes with \\" 
- No extra text, only JSON
- Make functional, runnable code
'''
    
    response = ollama_request(ai_prompt, model)
    return parse_json_response(response)


def main():
    parser = argparse.ArgumentParser(
        description="Generate files with local AI",
        epilog='Examples:\n  %(prog)s "portfolio with HTML CSS"\n  %(prog)s "Python CSV analyzer"'
    )
    parser.add_argument('prompt', help='What to generate')
    parser.add_argument('--dry-run', '-d', action='store_true', help='Preview only')
    parser.add_argument('--model', '-m', default='qwen2.5-coder:7b', help='AI model')
    
    banner()
    
    args = parser.parse_args()
    
    # Determine what to generate
    prompt_lower = args.prompt.lower()
    
    if 'portfolio' in prompt_lower or ('html' in prompt_lower and 'css' in prompt_lower):
        print("📁 Using portfolio template...")
        data = generate_portfolio()
    elif 'python' in prompt_lower and 'csv' in prompt_lower:
        print("🐍 Using Python CSV template...")
        data = generate_python_csv()
    else:
        print("🤖 Generating with AI...")
        data = ai_generate(args.prompt, args.model)
    
    # Extract files and instructions
    files = data.get("files", [])
    instructions = data.get("instructions", "")
    
    if not files:
        print("❌ No files to create")
        return
    
    # Show plan
    print(f"\\n📋 Will create {len(files)} file(s):")
    for i, f in enumerate(files, 1):
        print(f"  {i}. {f['name']} - {f['description']}")
    
    if instructions:
        print(f"\\n💡 Instructions: {instructions}")
    
    if args.dry_run:
        print("\\n🔍 DRY RUN - No files created")
        return
    
    # Confirm
    print(f"\\n⚠️  Create {len(files)} files in current directory?")
    if input("Continue? (y/N): ").lower() != 'y':
        print("Cancelled")
        return
    
    # Create files
    created = []
    for file_info in files:
        name = file_info['name']
        content = file_info['content']
        
        # Handle existing files
        if os.path.exists(name):
            if input(f"Overwrite {name}? (y/N): ").lower() != 'y':
                print(f"Skipped: {name}")
                continue
        
        # Write file
        try:
            with open(name, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Created: {name}")
            created.append(name)
        except Exception as e:
            print(f"❌ Error creating {name}: {e}")
    
    # Summary
    if created:
        print(f"\\n🎉 Created {len(created)} file(s):")
        for name in created:
            size = os.path.getsize(name)
            print(f"  📄 {name} ({size} bytes)")
    else:
        print("\\nNo files were created")


if __name__ == "__main__":
    main()