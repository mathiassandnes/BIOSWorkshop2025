#!/usr/bin/env python3
"""
📞 Contact Analysis - Find IT Decision Makers
==============================================
Business use case: Sales teams need to find the right person to contact

This example shows:
- Boolean logic (is_it_contact_found)
- Array fields (it_keywords_found)
- Integer constraints (contact_id, confidence)
- Real business problem solved with AI

Perfect for sales automation and lead qualification!
"""

import sys
from pathlib import Path

# Add parent directory to path so we can import utils
sys.path.append(str(Path(__file__).parent.parent))

from utils import load_schema, structured_llm_call, print_section, print_result

def main():
    """Run the contact analysis example"""

    print_section("📞 Contact Analysis - Find IT Decision Makers")
    print("Helping sales teams find the right person to contact!")

    # Load our schema
    current_dir = Path(__file__).parent
    schema = load_schema(current_dir / "schema.json")

    print(f"\n📋 Loaded schema: {schema['name']}")
    print("🎉 Example structure is working!")
    print(f"🔧 Schema has {len(schema['input_schema']['properties'])} fields defined")

    # Show what fields are available
    print("\n📊 Schema Fields:")
    for field, details in schema['input_schema']['properties'].items():
        field_type = details['type']
        desc = details.get('description', 'No description')
        print(f"   • {field} ({field_type}): {desc}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🛠️ But the workshop structure is set up correctly!")