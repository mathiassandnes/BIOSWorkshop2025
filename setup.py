#!/usr/bin/env python3
"""
🚀 BIOS Workshop 2025 Setup Script
==================================
Run this to verify your environment is ready for the workshop!
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is adequate"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required. You have:", sys.version)
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required = ['anthropic', 'dotenv']
    missing = []

    for package in required:
        try:
            __import__(package)
            print(f"✅ {package} installed")
        except ImportError:
            missing.append(package)
            print(f"❌ {package} not found")

    if missing:
        print(f"\n💡 Install missing packages:")
        print(f"pip install {' '.join(missing)}")
        if 'dotenv' in missing:
            print("   (or: pip install python-dotenv)")
        return False

    return True

def check_api_key():
    """Check if API key is configured"""
    config_file = Path("config/api_keys.env")

    if not config_file.exists():
        print("❌ config/api_keys.env not found")
        print("💡 Create this file and add your ANTHROPIC_API_KEY")
        return False

    content = config_file.read_text()
    if "your-anthropic-api-key-here" in content:
        print("❌ API key not configured")
        print("💡 Edit config/api_keys.env and add your real API key")
        return False

    if "ANTHROPIC_API_KEY=" in content:
        print("✅ API key configured")
        return True

    print("❌ API key format invalid")
    return False

def check_examples():
    """Check if example directories exist"""
    examples = [
        "01-simple-categorization",
        "02-contact-analysis",
        "03-text-classification",
        "04-data-extraction",
        "05-complete-recipe"
    ]

    for example in examples:
        if Path(example).exists():
            print(f"✅ {example}")
        else:
            print(f"❌ {example} missing")
            return False

    return True

def test_api_connection():
    """Test actual API connection"""
    try:
        from utils import create_client

        client = create_client()

        # Simple test call
        response = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=10,
            messages=[{"role": "user", "content": "Say 'Hello Workshop!'"}]
        )

        if response.content and "Hello" in response.content[0].text:
            print("✅ API connection working!")
            return True
        else:
            print("❌ API returned unexpected response")
            return False

    except Exception as e:
        print(f"❌ API connection failed: {e}")
        return False

def main():
    """Run all setup checks"""
    print("🧬 BIOS Workshop 2025 - Setup Verification")
    print("=" * 50)

    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("API Key Config", check_api_key),
        ("Example Directories", check_examples),
    ]

    all_passed = True

    for name, check_func in checks:
        print(f"\n🔍 Checking {name}...")
        if not check_func():
            all_passed = False

    if all_passed:
        print(f"\n🔍 Testing API Connection...")
        if test_api_connection():
            print("\n🎉 ALL CHECKS PASSED!")
            print("✅ Your environment is ready for the workshop!")
            print("\n🚀 Get started:")
            print("   cd 01-simple-categorization")
            print("   python main.py")
        else:
            print("\n⚠️  Setup complete but API test failed")
            print("💡 Check your API key and internet connection")
    else:
        print("\n❌ Setup incomplete")
        print("💡 Fix the issues above and run this script again")

if __name__ == "__main__":
    main()