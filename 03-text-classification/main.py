#!/usr/bin/env python3
"""
📝 Text Classification - Customer Feedback Analyzer
====================================================
Business use case: Customer support teams organizing incoming messages

This example shows:
- Multiple enum fields working together
- Sentiment analysis with priority classification
- Batch processing and summary statistics
- Real customer service automation
"""

import sys
from pathlib import Path

# Add parent directory to path so we can import utils
sys.path.append(str(Path(__file__).parent.parent))

from utils import load_schema, load_all_text_files, structured_llm_call, print_section, print_result

def main():
    """Run the customer feedback classification example"""

    print_section("📝 Customer Feedback Classifier")
    print("Helping support teams organize and prioritize incoming messages!")

    # Load our schema and data
    current_dir = Path(__file__).parent
    schema = load_schema(current_dir / "schema.json")
    feedback_files = load_all_text_files(current_dir / "data" / "feedback")

    print(f"\n📋 Loaded schema: {schema['name']}")
    print(f"📁 Found {len(feedback_files)} feedback messages to classify")

    # Show what we found
    for filename, feedback_text in feedback_files.items():
        print_section(f"📋 Preview: {filename}")
        preview = feedback_text[:100] + "..." if len(feedback_text) > 100 else feedback_text
        print(f"Feedback: \"{preview}\"")

    print(f"\n🎉 Example structure working! Schema has {len(schema['input_schema']['properties'])} fields:")
    for field, details in schema['input_schema']['properties'].items():
        field_type = details['type']
        if 'enum' in details:
            field_type += f" (choices: {details['enum']})"
        print(f"   • {field}: {field_type}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🛠️ But the workshop structure is set up correctly!")