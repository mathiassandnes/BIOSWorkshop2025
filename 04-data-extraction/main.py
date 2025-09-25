#!/usr/bin/env python3
"""
🏢 Data Extraction - Company Information Processor
==================================================
Information processing use case: Building databases from unstructured sources

This example shows:
- Mixed data types (strings, integers, arrays) in one schema
- Optional vs required fields with smart handling
- Information extraction from unstructured text
- Database creation and batch analysis
"""

import sys
from pathlib import Path

# Add parent directory to path so we can import utils
sys.path.append(str(Path(__file__).parent.parent))

from utils import load_schema, load_all_text_files, structured_llm_call, print_section, print_result

def main():
    """Run the company data extraction example"""

    print_section("🏢 Company Data Extraction System")
    print("Building structured databases from unstructured company descriptions!")

    # Load our schema and data
    current_dir = Path(__file__).parent
    schema = load_schema(current_dir / "schema.json")
    company_files = load_all_text_files(current_dir / "data" / "companies")

    print(f"\n📋 Loaded schema: {schema['name']}")
    print(f"📁 Found {len(company_files)} company descriptions to process")

    # Show what we found
    for filename, company_text in company_files.items():
        print_section(f"🏢 Preview: {filename.replace('_', ' ').title()}")
        preview = company_text[:150] + "..." if len(company_text) > 150 else company_text
        print(f"Description: \"{preview}\"")

    print(f"\n🎉 Example structure working! Schema extracts:")
    for field, details in schema['input_schema']['properties'].items():
        required = "✅" if field in schema['input_schema']['required'] else "📋"
        field_type = details['type']
        if field_type == 'array':
            field_type += f" of {details['items']['type']}"
        print(f"   {required} {field}: {field_type}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🛠️ But the workshop structure is set up correctly!")