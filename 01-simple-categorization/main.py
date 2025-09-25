#!/usr/bin/env python3
"""
🛡️ Simple Content Profanity Filter
===================================
Perfect starting point for learning structured output!

This example shows:
- Just 2 fields: allowed + confidence
- Enum for predefined choices (yes/no)
- Integer with validation (0-100)
- Loading schema from JSON
- Processing multiple text files

Real-world use case: Automatically filter user-generated content
for online communities, chat systems, and social platforms!
"""

import sys
from pathlib import Path

# Add parent directory to path so we can import utils
sys.path.append(str(Path(__file__).parent.parent))

from utils import load_schema, load_all_text_files, structured_llm_call, print_section, print_result

def filter_content(message_text, schema):
    """
    Check if content should be allowed or blocked based on profanity/inappropriate language
    """

    prompt = f"""Please determine if this message should be allowed or blocked in an online community:

Message: "{message_text}"

Consider:
- Profanity, offensive language, or inappropriate content
- Personal attacks, harassment, or hostile tone
- Spam or irrelevant content
- Community guidelines and family-friendly standards

Return 'yes' if the content should be ALLOWED (clean, appropriate)
Return 'no' if the content should be BLOCKED (inappropriate, offensive)

Provide your decision with a confidence score."""

    return structured_llm_call(prompt, schema)

def main():
    """Run the content profanity filter example"""

    print_section("🛡️ Simple Content Profanity Filter")
    print("Learning structured output with just 2 fields: allowed + confidence")

    # Load our schema and data
    current_dir = Path(__file__).parent
    schema = load_schema(current_dir / "schema.json")

    # Check if we have data files, if not create some sample ones
    messages_dir = current_dir / "data" / "messages"
    if not messages_dir.exists():
        messages_dir.mkdir(parents=True)

        # Create sample messages
        sample_messages = {
            "message1.txt": "Hey everyone! Thanks for joining our community. Looking forward to great discussions!",
            "message2.txt": "This is complete garbage! What kind of idiots are running this place?",
            "message3.txt": "Can anyone help me with my Python code? I'm stuck on this problem.",
            "message4.txt": "You're all morons and this community sucks. Go to hell!",
            "message5.txt": "Great tutorial! Really helpful explanations. Thanks for sharing."
        }

        for filename, content in sample_messages.items():
            (messages_dir / filename).write_text(content)

    messages = load_all_text_files(messages_dir)

    print(f"\n📋 Loaded schema: {schema['name']}")
    print(f"📁 Found {len(messages)} messages to filter")

    # Filter each message
    results = []

    for filename, message_text in messages.items():
        print_section(f"🔍 Filtering: {filename}")

        # Show the message (truncated if long)
        preview = message_text[:100] + "..." if len(message_text) > 100 else message_text
        print(f"Message: \"{preview}\"")

        # Get filtering decision
        result = filter_content(message_text, schema)

        if result:
            results.append({"file": filename, "result": result})

            # Print results with emojis
            emoji = "✅" if result["allowed"] == "yes" else "❌"
            status = "ALLOWED" if result["allowed"] == "yes" else "BLOCKED"

            print_result(
                f"{emoji} Filter Decision: {status}",
                result
            )

            # Show confidence level with visual indicator
            confidence = result["confidence"]
            if confidence >= 90:
                conf_emoji = "🎯🎯🎯"
            elif confidence >= 75:
                conf_emoji = "🎯🎯"
            elif confidence >= 60:
                conf_emoji = "🎯"
            else:
                conf_emoji = "🤔"

            print(f"{conf_emoji} Confidence Level: {confidence}%")

        else:
            print("❌ Filtering failed")

    print(f"\n🎉 Workshop setup is working! Found {len(results)} results.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        if "API key not found" in str(e):
            print(f"\n{e}")
            print("\n💡 To fix this:")
            print("1. Go to https://console.anthropic.com/")
            print("2. Get your API key")
            print("3. Add it to config/api_keys.env")
        else:
            print(f"❌ Error: {e}")
            print("\n🛠️ But the workshop structure is set up correctly!")