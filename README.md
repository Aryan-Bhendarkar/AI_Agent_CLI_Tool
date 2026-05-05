# AI Agent CLI Tool — Assignment 02

A conversational CLI agent that reasons through tasks and produces real output files.  
Powered by **Groq** (free tier, no credit card required).

## Project Structure

```
CLI Tool/
├── main.py       ← Start here: CLI entry point
├── agent.py      ← Brain: AI reasoning loop (START/THINK/TOOL/OBSERVE/OUTPUT)
├── tools.py      ← Hands: file/directory/command execution
├── prompt.py     ← Soul: system prompt (tune here for output quality)
├── .env          ← Your Groq API key (NOT in version control)
├── .env.example  ← Template for .env
├── .gitignore    ← Excludes .env, __pycache__, venv, etc.
└── requirements.txt
```

## Quick Start

### 1. Get a free Groq API key
Go to [console.groq.com](https://console.groq.com) → Sign up → Create API key (instant, no card needed).

### 2. Set up your .env file
```bash
cp .env.example .env
# Edit .env and paste your key: GROQ_API_KEY=gsk_...
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the agent
```bash
python main.py
```

### 5. Try it
```
You: Clone the Scaler Academy website with modern design
```

The agent will loop through reasoning steps, create a `scaler_clone/index.html` file, and you can open it in your browser.

---

## How It Works

**The reasoning loop:**
```
User: "Build a Scaler website clone"
         ↓
[START]   Agent acknowledges the task
         ↓
[THINK]   Agent plans: "I need to create a folder, then write HTML"
         ↓
[TOOL]    Agent runs: create_directory("scaler_clone")
         ↓
[OBSERVE] Result: "Directory created"
         ↓
[THINK]   Agent thinks: "Now I'll write the HTML file"
         ↓
[TOOL]    Agent runs: write_file({"path": "...", "content": "..."})
         ↓
[OBSERVE] Result: "File written (12345 chars)"
         ↓
[OUTPUT]  Agent concludes: "Scaler clone created at scaler_clone/index.html"
```

Every step is printed to your terminal so you see the agent thinking in real-time.

---

## File Descriptions

| File | Purpose | When to Edit |
|---|---|---|
| `main.py` | Runs the CLI loop | Only if you want to change the terminal UI |
| `agent.py` | The AI reasoning loop | Only if you want to swap the AI model |
| `tools.py` | Functions the agent can call | Add new tools here (e.g., screenshot, email) |
| `prompt.py` | The system prompt | **Change this to improve output quality** |
| `.env.example` | Template for `.env` | Keep this in version control |
| `.env` | Your API key | **Never commit this** (in .gitignore) |

---

## Customization

### To improve website quality
Edit `prompt.py` — the `SYSTEM_PROMPT` variable. Be specific about:
- Colors (hex codes)
- Layout (grid, flexbox, spacing)
- Typography (fonts, sizes, weights)
- Effects (shadows, gradients, transitions)

Example:
```python
SYSTEM_PROMPT = """
When building a website:
- Use colors: #ff6b35 (orange), #0f172a (dark navy), #ffffff (white)
- Font: Inter, sans-serif
- Hero section: centered, bold headline, gradient text
...
"""
```

### To add a new tool
1. Write the function in `tools.py`
2. Add it to `TOOL_MAP` dictionary
3. Mention it in `SYSTEM_PROMPT` so the agent knows it exists

Example:
```python
# In tools.py
def take_screenshot(args) -> str:
    """Take a screenshot and save to file."""
    ...

# Add to TOOL_MAP
TOOL_MAP = {
    ...
    "take_screenshot": take_screenshot,
}

# In prompt.py, add to SYSTEM_PROMPT:
# take_screenshot → args: {"path": "screenshot.png"}
```

---

## Pushing to GitHub

### First time setup
```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AI Agent CLI Tool with Groq integration"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/Aryan-Bhendarkar/AI_Agent_CLI_Tool.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### On subsequent changes
```bash
git add .
git commit -m "Description of changes"
git push
```

---

## Example Prompts to Try

```
You: Clone the Scaler Academy website

You: Create a Todo app in HTML/CSS/JS with add, delete, and complete features

You: Build a landing page for an AI startup with hero, features, pricing, and FAQ sections

You: Create a portfolio website showcasing projects with dark theme
```

---

## Troubleshooting

**Error: "GROQ_API_KEY not found"**
- Make sure you created `.env` file (not `.env.example`)
- Make sure you added your actual API key to `.env`

**Error: "Unknown tool 'X'"**
- The agent tried to use a tool that doesn't exist
- Check `tools.py` for available tools, or add it

**Agent gets stuck / keeps thinking**
- The agent has a 60-step safety limit
- Simpler prompts work better (avoid "build a full web app" — use specific tasks)

**Generated HTML looks bad**
- Edit `prompt.py` and be more specific about design, colors, and layout
- The better your prompt, the better the output

---

## What You Learned

✅ **Project structure** — separating concerns into different files  
✅ **API integration** — calling Groq's API with Python  
✅ **Agentic loops** — START/THINK/TOOL/OBSERVE/OUTPUT pattern  
✅ **Tool calling** — how AI agents can trigger code on your computer  
✅ **Prompt engineering** — how to guide AI to produce quality output  
✅ **Git & GitHub** — version control for real projects  

This is a **production-ready architecture**. You can use this structure for:
- Chatbots with memory
- Automation agents (auto-email, auto-report)
- Code generation tools
- Data processing pipelines

---

## License

MIT. Feel free to use, modify, and share.

---

**Now go push this to GitHub and make your YouTube demo! 🚀**
