# ⚡ Nomi Quick Reference Card

## 🚀 Installation & Setup

```bash
# Install
pip3 install -r requirements.txt

# Test
python3 test_azure_simple.py

# Run
python3 nomi.py
```

## 💬 Basic Commands

```bash
# Interactive chat
python3 nomi.py

# Quick message
python3 nomi.py "your message"

# Open task manager
python3 nomi.py --tasks

# View profile
python3 nomi.py --profile

# View stats
python3 nomi.py --stats

# Start in specific mode
python3 nomi.py --mode [chatbot|assistant|motivation|focus]
```

## 🎮 In-Chat Commands

| Command | Action |
|---------|--------|
| `/help` | Show all commands |
| `/mode` | Change interaction mode |
| `/tasks` | Manage tasks |
| `/profile` | Edit your profile |
| `/stats` | View statistics |
| `/clear` | Clear conversation history |
| `/exit` | Quit Nomi |

## 🎭 The 4 Modes

- **💬 Chatbot** - Friendly, casual conversation
- **📊 Assistant** - Productivity, planning, organization
- **🌟 Motivation** - Encouragement, support, celebrating wins
- **🎯 Focus** - Stay on track, minimize distractions

Switch with `/mode` command or `--mode` flag

## ✅ Task Management

In interactive mode, type `/tasks` then:

| Key | Action |
|-----|--------|
| `a` | Add new task |
| `c` | Complete task |
| `d` | Delete task |
| `v` | View task details |
| `b` | Back to chat |

## 🎯 Common Use Cases

### Morning Planning
```bash
python3 nomi.py --mode assistant
# Then: "Help me prioritize my day"
```

### Quick Motivation
```bash
python3 nomi.py --mode motivation
# Then: "I'm feeling stuck"
```

### Focus Session
```bash
python3 nomi.py --mode focus
# Then: "Keep me focused for 2 hours"
```

### Add Tasks
```bash
python3 nomi.py
# Type: /tasks, then press 'a'
```

### Check Progress
```bash
python3 nomi.py --stats
```

## 🔷 Azure OpenAI Config

**Current Setup:**
```
AI_PROVIDER=azure
AZURE_OPENAI_ENDPOINT=https://facets-gpt4.openai.azure.com
AZURE_OPENAI_KEY=your_key
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2024-05-01-preview
```

**Test Connection:**
```bash
python3 test_azure_simple.py
```

## 🔄 Switch AI Providers

Edit `.env`:

**Use Azure OpenAI:**
```
AI_PROVIDER=azure
```

**Use Anthropic Claude:**
```
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=your_key
```

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `START_HERE.md` | ⭐ Quick start - begin here |
| `SETUP_COMPLETE.md` | What was done + testing |
| `AZURE_SETUP.md` | Azure-specific guide |
| `QUICKSTART.md` | 5-minute tutorial |
| `FEATURES.md` | Complete feature list |
| `README.md` | Full documentation |
| `QUICK_REFERENCE.md` | This file! |

## 🐛 Quick Troubleshooting

**Import errors:**
```bash
pip3 install -r requirements.txt
```

**Connection issues:**
```bash
python3 test_azure_simple.py
```

**Check config:**
```bash
cat .env
```

**Verify installation:**
```bash
python3 -c "import openai; print('✓ openai installed')"
python3 -c "import rich; print('✓ rich installed')"
```

## 💡 Pro Tips

1. **Profile first**: Set up `/profile` for personalized responses
2. **Use modes**: Switch modes based on your current need
3. **Daily check-ins**: Start/end day with Nomi for planning/reflection
4. **Task everything**: Track even small tasks for better stats
5. **Be natural**: Just talk normally, Nomi understands context

## 🎨 Example Conversations

**Planning:**
```
You: Help me organize my work week
Nomi: [Gives organized plan and suggests priorities]
You: /tasks
[Add tasks based on conversation]
```

**Motivation:**
```
You: /mode
[Switch to motivation]
You: I completed 5 tasks today but feeling exhausted
Nomi: [Celebrates progress, suggests self-care]
```

**Focus:**
```
You: /mode
[Switch to focus]
You: I have 90 minutes for deep work
Nomi: [Gives clear next steps, helps prioritize]
```

## 📊 File Locations

```
/Users/facets/Documents/Nomi_agent/
├── Core files        (*.py)
├── Config            (.env, config.py)
├── Tests             (test_*.py)
├── Docs              (*.md)
└── data/             (Created on first run)
    ├── conversation.json
    ├── tasks.json
    └── user_profile.json
```

## 🔑 Key Features

✅ Dual AI (Azure + Claude)  
✅ 4 Interaction Modes  
✅ Full Task System  
✅ Personal Memory  
✅ Beautiful CLI  
✅ Privacy-First  
✅ Stats & Analytics  
✅ Profile Customization  

## ⚡ Speed Tips

**Fastest way to...**

Add task: `python3 nomi.py` → `/tasks` → `a`  
Get advice: `python3 nomi.py "your question"`  
Check stats: `python3 nomi.py --stats`  
Switch mode: In chat → `/mode` → choose number  
Clear history: In chat → `/clear`  

## 🎯 Daily Workflow

**Morning:**
```bash
python3 nomi.py --mode assistant
"Let's plan my day"
/tasks  # Add today's tasks
```

**During Work:**
```bash
python3 nomi.py --mode focus
"Keep me on track"
```

**Evening:**
```bash
python3 nomi.py
"Let's review my day"
/stats  # Check progress
```

---

**Keep this file handy!** Bookmark it for quick reference. 🔖

**Need help?** → `START_HERE.md`  
**Want details?** → `SETUP_COMPLETE.md`  
**Azure specific?** → `AZURE_SETUP.md`

