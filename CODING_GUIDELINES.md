# 📝 Coding Guidelines for LangChain Projects

## 🎯 Code Style Principles

### 1. Simplicity First
- Write very simple, modular, beginner-friendly code
- Use simple functions, avoid complex class hierarchies
- No use of `self` unless absolutely necessary
- Limited number of functions
- Straightforward implementations

### 2. Code Organization
- **Validation methods** first
- **Processing methods** next  
- **Utility methods** last
- Helper methods at top or bottom

### 3. Dependencies
- **NO version numbers** in requirements.txt
- Let students use latest versions
- Install all packages in project's virtual environment

### 4. Testing Approach
- **NO test files** to create
- Tests performed by input or separate files when needed
- Keep it simple and practical

### 5. Data Management
- Use **small, unique IDs** (not large timestamp-based numbers)
- IDs should be suitable for SQL and MongoDB

### 6. Development Process
- Work in **very small steps**
- Start with summary plan outlining agents and flow
- Focus on one agent/component at a time
- Ask for confirmation before creating new agents
- Keep instructions simple and clear for students

### 7. Documentation
- **Only README.md** - no extra documentation files
- No PROJECT_SUMMARY.md, IMPLEMENTATION_REPORT.md, etc.
- Keep documentation concise and practical

## 🔧 LangChain Specific Guidelines

### Agents (LangChain 1.0+)
- Use **`create_agent`** from `langchain.agents` (official stable API)
- Built on LangGraph for reliable graph-based execution
- Simple syntax: `create_agent(llm, tools=[...], system_prompt="...")`
- Always include system prompts: `system_prompt="You are a helpful assistant. Use tools only when it's required, in other cases give the response by your pre-trained data."`
- Model can be LLM object or model string (e.g., "gpt-4o")
- Create agents directly, don't wrap in functions unless reused elsewhere
- Message format: `{"messages": [{"role": "user", "content": "..."}]}`
- Extract results simply: `result["messages"][-1].content`
- No need for separate `langgraph` package - it's built into langchain 1.0+

### Parsers
- **NO JsonOutputParser** or structured output parsers
- Use simple **StrOutputParser** only
- Avoid `.partial()` and `get_format_instructions()`
- Keep prompts simple and direct

### Package Installation
- Always use package names **without versions**
- Example: `langchain` not `langchain==0.3.13`
- In notebooks: use `%pip install` not `!pip install`
- **NO langgraph needed** - `create_agent` is built into `langchain` 1.0+

### Code Structure
- Use simple functions, not complex classes
- Use `@tool` decorator for custom tools
- Keep chains simple with pipe operator `|`
- Use clear, descriptive variable names
- Add emoji comments for visual clarity (🔧 🤖 📥 etc.)
- **Don't create small functions for each section** - use direct chaining instead
- Only create functions if they will be reused in other files
- For agents, create them directly: `create_agent(llm, tools=[...], system_prompt="...")`
- For chains, use direct chaining: `(prompt | llm | parser).invoke(...)`
- Simplify result extraction: `result["messages"][-1].content`

### UI/Streamlit Guidelines
- Keep CSS minimal and simple
- Avoid unnecessary validations
- Use columns efficiently
- Don't create unnecessary helper functions
- Keep UI code clean and readable

## 📁 Project Structure

```
project-name/
├── app.py                 # Main application
├── chains.py              # LangChain logic
├── tools.py               # Custom tools (if needed)
├── requirements.txt       # Dependencies (no versions!)
├── README.md              # Single documentation file
├── .gitignore
└── demo.ipynb            # Colab demo (optional)
```

## ✅ Do's and Don'ts

### ✅ DO
- Use simple, readable code
- Add emoji comments for clarity
- Use straightforward function names
- Keep everything modular
- Use StrOutputParser only
- Work in small, testable steps
- Focus on one component at a time
- Use direct chaining: `(prompt | llm | parser).invoke(...)`
- Create agents directly with system prompts
- Extract results simply: `result["messages"][-1].content`
- Keep CSS minimal
- Use virtual environments

### ❌ DON'T
- Don't use JsonOutputParser
- Don't use format instructions with `.partial()`
- Don't add version numbers to requirements
- Don't create test files
- Don't create multiple documentation files
- Don't use complex class hierarchies
- Don't use `self` unnecessarily
- Don't make too many validation checks
- **Don't create small functions for each section** (e.g., `create_llm()`, `create_goal_chain()`, etc.)
- Don't wrap chains in functions unless they're reused in other files
- Don't create unnecessary helper functions for simple operations
- Don't use excessive CSS
- Don't create unnecessary columns or layouts

## 🎓 For Students

This coding style is designed to:
- Be easy to understand for beginners
- Focus on core concepts, not complexity
- Allow flexibility with package versions
- Minimize setup friction
- Make code readable and maintainable

---

**Remember**: Simple, clear, and beginner-friendly is always better than complex and "clever".
