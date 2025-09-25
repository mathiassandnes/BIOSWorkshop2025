# 🧬 BIOS Workshop 2025: Structured Output with LLMs

**Learn to build reliable AI applications using structured outputs**

## 🚀 Quick Start

1. **Set your API key:**
   ```bash
   # Add your key to config/api_keys.env
   ANTHROPIC_API_KEY=your-api-key-here
   ```

2. **Install dependencies:**
   ```bash
   pip install anthropic python-dotenv
   ```

3. **Run the setup check:**
   ```bash
   python setup.py
   ```

4. **Try your first example:**
   ```bash
   cd 01-simple-categorization
   python main.py
   ```

## 📚 Workshop Examples (Progressive Learning)

### **🟢 Start Here: Simple Examples**
- **`01-simple-categorization/`** - Content profanity filter (2 fields: yes/no + confidence)
- **`02-contact-analysis/`** - Find IT decision makers (arrays, booleans, business logic)

### **🟡 Intermediate: More Complex**
- **`03-text-classification/`** - Customer feedback classifier (multiple enums, sentiment)
- **`04-data-extraction/`** - Extract company data (mixed types, optional fields)

### **🔴 Advanced: Master Template**
- **`05-complete-recipe/`** - The complete guide (every data type, production-ready)

## 🎯 Learning Path

1. **Master the basics** with examples 01-02
2. **Handle complexity** with examples 03-04
3. **Study the master template** in example 05
4. **Build your own application** using these patterns

## 🏆 Workshop Activities

### **Phase 1: Explore & Understand**
- Run all examples to see structured outputs in action
- Modify schemas and see how AI responses change
- Try different data types and validation rules

### **Phase 2: Build Your Own**
- Pick a domain (email classification, product reviews, etc.)
- Create your own schema using the patterns you learned
- Build a working application with error handling

### **Phase 3: Competition**
- **Creative Track:** Build something amazing with prompts
- **Technical Track:** Build with Hugging Face models or advanced APIs
- Present your creation to the group!

## 💡 Key Concepts You'll Learn

- **Schema Design:** JSON schemas that guide AI responses
- **Data Types:** Strings, integers, enums, arrays, objects
- **Validation:** Min/max values, required fields, error handling
- **Real Applications:** Content moderation, business automation, data processing
- **Production Patterns:** Confidence scoring, retry logic, user feedback

## 🛠️ Repository Structure

```
BIOSWorkshop2025/
├── README.md                    # This guide
├── setup.py                     # Environment check
├── utils.py                     # Shared utilities
├── config/api_keys.env          # Your API keys
├── 01-simple-categorization/    # Beginner: 2-field filter
├── 02-contact-analysis/         # Business logic example
├── 03-text-classification/      # Multiple categories
├── 04-data-extraction/          # Mixed data types
└── 05-complete-recipe/          # Master template
```

## 🎓 For Instructors

This repository contains everything needed to run a hands-on AI workshop:

- **Progressive examples** from simple to complex
- **Real business use cases** that students can relate to
- **Complete code templates** students can modify and extend
- **Built-in competition structure** for both programmers and prompters

**Time needed:** 4-6 hours total
**Group size:** 2-4 people per team works best
**Prerequisites:** Basic programming skills helpful but not required

## 📞 Need Help?

- Check `setup.py` for environment issues
- Look at the README in each example folder
- All examples include extensive comments
- API documentation: [Anthropic](https://docs.anthropic.com/) | [OpenAI](https://platform.openai.com/docs)

---

**Ready to build the future with AI? Start with `01-simple-categorization/`!** 🚀