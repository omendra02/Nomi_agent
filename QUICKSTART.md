# 🚀 Quick Start Guide

Get up and running with Nomi in 5 minutes!

## Step 1: Get Your API Key

1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Sign up or log in
3. Navigate to API Keys
4. Create a new API key and copy it

💡 **Tip**: Anthropic offers free credits for new users!

## Step 2: Install Nomi

### Option A: Automatic Setup (Recommended)
```bash
cd /Users/facets/Documents/Nomi_agent
./setup.sh
```

Follow the prompts, then edit `.env` to add your API key:
```bash
nano .env
```

### Option B: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit and add your API key
nano .env
```

## Step 3: Start Chatting!

```bash
python nomi.py
```

That's it! You're now talking to Nomi. 🎉

## Your First Conversation

Try these to get started:

1. **Introduce yourself:**
   ```
   Hi Nomi! I'm [your name]. I'm working on [project/goal] and I want to stay organized.
   ```

2. **Set up your profile:**
   ```
   /profile
   ```
   Then add your interests, work style, and daily routine.

3. **Add your first task:**
   ```
   /tasks
   ```
   Press 'a' to add a task.

4. **Get daily motivation:**
   ```
   /mode
   ```
   Select "motivation" mode, then ask:
   ```
   What should I focus on today?
   ```

## Quick Commands Cheat Sheet

### In Chat:
- Type naturally to talk
- `/help` - Show commands
- `/mode` - Change mode (chatbot/assistant/motivation/focus)
- `/tasks` - Manage tasks
- `/profile` - Edit profile
- `/exit` - Quit

### From Terminal:
```bash
# Quick message
python nomi.py "How should I start my day?"

# Task manager
python nomi.py --tasks

# Statistics
python nomi.py --stats

# Motivation mode
python nomi.py --mode motivation "I need encouragement"
```

## Example Use Cases

### Morning Routine
```bash
python nomi.py --mode assistant
```
Then: "Let's plan my day. What are my priorities?"

### Feeling Stuck
```bash
python nomi.py --mode motivation
```
Then: "I'm feeling overwhelmed. Help me break this down."

### Focus Time
```bash
python nomi.py --mode focus
```
Then: "I have 2 hours to work. What's the best use of my time?"

### End of Day
```bash
python nomi.py
```
Then: "Let's review what I accomplished today"

## Pro Tips

1. **Be conversational**: Nomi understands natural language. Don't overthink it!

2. **Use modes strategically**: 
   - Morning → Assistant mode (planning)
   - Work time → Focus mode
   - Breaks → Chatbot mode
   - Need boost → Motivation mode

3. **Build your profile**: The more Nomi knows about you, the better the suggestions!

4. **Regular check-ins**: Quick daily chats help Nomi understand your rhythm

5. **Task everything**: Even small tasks. It helps build your productivity stats!

## Common Issues

### "No API key" error
Edit your `.env` file and make sure it has:
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

### Import errors
```bash
pip install -r requirements.txt
```

### Permission errors
```bash
chmod +x nomi.py
chmod +x setup.sh
```

## Next Steps

Once you're comfortable:

1. **Customize personality**: Edit your profile to fine-tune Nomi's responses
2. **Set goals**: Add goals in your profile and review them weekly
3. **Track habits**: Use tasks for recurring habits
4. **Daily reviews**: End each day with a quick chat to reflect

## Need Help?

- Check the full [README.md](README.md) for detailed documentation
- Review available commands with `/help` in chat
- Check your data in the `data/` folder

---

**Happy organizing! Nomi is here to make your days smoother. 🤖✨**

