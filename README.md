# 🤖 Nomi - Your Personal AI Companion

**Nomi** is your friendly, intelligent personal assistant that helps you stay organized, motivated, and productive. Built with Claude AI, Nomi adapts to your personality, remembers your preferences, and feels like chatting with a supportive friend.

## ✨ Features

### 💬 Natural Conversations
- Chat naturally with an AI that understands context and remembers your conversations
- Warm, empathetic personality that adapts to your mood
- Never robotic - feels like talking to a real companion

### 📋 Smart Task Management
- Create, organize, and track tasks with priorities and due dates
- Get reminders for overdue tasks and upcoming deadlines
- View statistics and completion rates
- Focus on what matters most

### 🎯 Multiple Modes
- **Chatbot Mode**: Casual, supportive conversation
- **Assistant Mode**: Productivity-focused task management
- **Motivation Mode**: Encouragement and positive energy
- **Focus Mode**: Stay on track with minimal distractions

### 👤 Personal Profile
- Customize Nomi to understand your interests, work style, and daily routine
- Set goals and track habits
- Nomi learns about you and provides more personalized responses

### 📊 Insights & Analytics
- Track your productivity with task statistics
- Monitor completion rates and streaks
- Visualize your progress over time

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- **One of the following AI providers:**
  - Azure OpenAI credentials ([Azure Portal](https://portal.azure.com/)) ✨ **Configured!**
  - OR Anthropic API key ([get one here](https://console.anthropic.com/))

### Installation

1. **Clone or download this repository**
```bash
cd /Users/facets/Documents/Nomi_agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure your AI provider**

**Option A: Using Azure OpenAI (Already configured! ✓)**
Your `.env` file is already set up with Azure OpenAI credentials. Just verify it looks correct:
```bash
cat .env
```

**Option B: Using Anthropic Claude**
```bash
# Edit .env and change:
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=your_anthropic_key_here
```

4. **Test your setup (recommended)**
```bash
python3 test_azure_simple.py
```

5. **Run Nomi!**
```bash
python3 nomi.py
```

📘 **See [AZURE_SETUP.md](AZURE_SETUP.md) for detailed Azure OpenAI setup and testing.**

## 📖 Usage

### Interactive Chat Mode
Start a conversation with Nomi:
```bash
python nomi.py
```

Once in chat mode, you can:
- Just type naturally to chat with Nomi
- Use `/help` to see available commands
- Use `/mode` to switch between modes
- Use `/tasks` to manage your to-do list
- Use `/profile` to customize your profile
- Use `/exit` to quit

### Quick Commands

**Send a quick message without entering interactive mode:**
```bash
python nomi.py "How should I prioritize my tasks today?"
```

**Open specific features directly:**
```bash
# Task manager
python nomi.py --tasks

# View your profile
python nomi.py --profile

# See statistics
python nomi.py --stats

# Set a specific mode
python nomi.py --mode motivation "I'm feeling unmotivated today"
```

### Available Chat Commands

While chatting with Nomi, use these commands:

| Command | Description |
|---------|-------------|
| `/help` | Show available commands |
| `/mode` | Change interaction mode (chatbot/assistant/motivation/focus) |
| `/tasks` | Open task manager |
| `/profile` | View and edit your profile |
| `/stats` | View task statistics |
| `/clear` | Clear conversation history |
| `/exit` | Exit Nomi |

## 💡 Tips & Best Practices

### Getting the Most Out of Nomi

1. **Personalize Your Profile**: Take a few minutes to set up your profile with your interests, work style, and daily routine. This helps Nomi give you more relevant and personalized responses.

2. **Use Different Modes**: Switch modes based on what you need:
   - Start your day in **Assistant mode** to plan tasks
   - Switch to **Focus mode** when you need to concentrate
   - Use **Motivation mode** when you need a boost
   - Chat casually in **Chatbot mode** when you need to talk

3. **Be Specific with Tasks**: When adding tasks, include:
   - Clear, actionable titles
   - Due dates for time-sensitive items
   - Priority levels to stay focused

4. **Regular Check-ins**: Start or end your day by chatting with Nomi:
   - "What should I focus on today?"
   - "Let's review what I accomplished"
   - "Help me plan tomorrow"

5. **Natural Language**: Don't overthink it! Just talk to Nomi like you would a friend:
   - "I'm feeling overwhelmed with work"
   - "Can you help me break down this big project?"
   - "I need motivation to finish this task"

## 🎨 Customization

### Personality & Tone

Edit your preferences through the profile interface or directly in your user profile file:

```bash
python nomi.py --profile
```

Available preferences:
- **emoji_level**: `none`, `minimal`, `moderate`, `lots`
- **response_length**: `concise`, `balanced`, `detailed`
- **default_mode**: `chatbot`, `assistant`, `motivation`, `focus`

### Work Style Examples

When setting up your profile, describe your work style:
- "I prefer working in focused 90-minute blocks"
- "I'm a morning person who's most productive before noon"
- "I work best with frequent breaks and variety"
- "I like to tackle the hardest tasks first"

### Daily Routine Examples

Help Nomi understand your schedule:
- "Wake at 6am, work 9-5, gym at 6pm, wind down at 9pm"
- "Freelancer with flexible hours, prefer deep work in the morning"
- "Student with classes MWF, study time in the afternoon"

## 📁 Data & Privacy

All your data is stored locally on your computer:

- **Conversations**: `data/conversation.json`
- **Tasks**: `data/tasks.json`
- **Profile**: `data/user_profile.json`

Your data never leaves your machine except for the API calls to Claude (via Anthropic's secure API). Only your messages and Nomi's responses are sent to Claude - your local files, tasks, and profile data remain private.

## 🛠️ Troubleshooting

### "No API key found" error
Make sure you:
1. Created a `.env` file (copy from `.env.example`)
2. Added your actual Anthropic API key
3. The key is on a line like: `ANTHROPIC_API_KEY=sk-ant-...`

### Import errors
Make sure you installed all requirements:
```bash
pip install -r requirements.txt
```

### Tasks not saving
Check that the `data/` directory exists and you have write permissions:
```bash
mkdir -p data
chmod 755 data
```

### Connection errors
- Check your internet connection
- Verify your API key is valid at https://console.anthropic.com/
- Make sure you have API credits available

## 🚧 Roadmap

Future enhancements planned:
- [ ] Web interface for easier access
- [ ] Mobile app companion
- [ ] Calendar integration
- [ ] Habit tracking with streaks
- [ ] Voice input/output
- [ ] Team/shared task features
- [ ] Data export and backup tools
- [ ] Custom personality templates

## 🤝 Contributing

This is a personal project, but suggestions and improvements are welcome! Feel free to:
- Report bugs or issues
- Suggest new features
- Share your customizations
- Improve documentation

## 📝 License

MIT License - feel free to modify and use for your own personal assistant!

## 🙏 Acknowledgments

- Built with [Anthropic's Claude](https://www.anthropic.com/) AI
- CLI powered by [Rich](https://github.com/Textualize/rich)
- Inspired by the need for a truly personal, helpful AI companion

---

**Made with ❤️ for better productivity and daily balance**

*Nomi - Your day, smoother and more meaningful.*

