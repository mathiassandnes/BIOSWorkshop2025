"""
Utility functions for the BIOS Workshop
Handles API key loading and common functionality
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic

def load_api_key():
    """Load API key from config/api_keys.env"""
    # Load environment variables from config file
    config_path = Path(__file__).parent / "config" / "api_keys.env"
    load_dotenv(config_path)

    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key or api_key == "your-anthropic-api-key-here":
        raise ValueError(
            "❌ API key not found!\n"
            "Please add your Anthropic API key to config/api_keys.env\n"
            "Get your key from: https://console.anthropic.com/"
        )

    return api_key

def create_client():
    """Create an Anthropic client with loaded API key"""
    api_key = load_api_key()
    return Anthropic(api_key=api_key)

def load_schema(schema_path):
    """Load a JSON schema file"""
    with open(schema_path, 'r') as f:
        return json.load(f)

def load_text_file(file_path):
    """Load a text file and return its contents"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read().strip()

def load_all_text_files(directory_path):
    """Load all .txt files from a directory"""
    directory = Path(directory_path)
    files = {}

    for txt_file in directory.glob("*.txt"):
        files[txt_file.stem] = load_text_file(txt_file)

    return files

def structured_llm_call(prompt, schema, model="claude-3-5-haiku-20241022"):
    """
    Make a structured LLM call with error handling

    Args:
        prompt (str): The prompt to send to the LLM
        schema (dict): The structured output schema
        model (str): The model to use

    Returns:
        dict or None: The structured response, or None if error
    """
    try:
        client = create_client()

        response = client.messages.create(
            model=model,
            max_tokens=1500,
            temperature=0,
            tools=[schema],
            messages=[{"role": "user", "content": prompt}]
        )

        # Extract the structured result
        for content in response.content:
            if content.type == "tool_use" and content.name == schema["name"]:
                return content.input

        return None

    except Exception as e:
        print(f"❌ Error calling LLM: {e}")
        return None

def print_section(title):
    """Print a nice section header"""
    print(f"\n{'='*60}")
    print(f"🎯 {title}")
    print(f"{'='*60}")

def print_result(title, data, emoji="✅"):
    """Print formatted results"""
    print(f"\n{emoji} {title}")
    print("-" * 40)

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list):
                print(f"📋 {key}: {', '.join(str(v) for v in value)}")
            elif isinstance(value, bool):
                print(f"{'✅' if value else '❌'} {key}: {value}")
            elif isinstance(value, (int, float)):
                print(f"🔢 {key}: {value}")
            else:
                print(f"📝 {key}: {value}")
    else:
        print(str(data))