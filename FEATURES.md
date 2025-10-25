# ✨ Nomi Features Overview

A comprehensive guide to everything Nomi can do for you.

---

## 🎭 Personality & Interaction Modes

Nomi has four distinct modes to match your needs:

### 💬 Chatbot Mode (Default)
**Best for:** Casual conversation, getting to know Nomi, general questions

**Personality:**
- Warm and friendly
- Conversational and supportive
- Like chatting with a close friend
- Balanced between helpful and casual

**Example prompts:**
- "How are you doing today?"
- "Tell me something interesting"
- "I need someone to talk to"
- "What do you think about [topic]?"

---

### 📊 Assistant Mode
**Best for:** Task planning, organization, productivity work

**Personality:**
- Action-oriented
- Focused on productivity
- Clear and structured responses
- Helps prioritize and organize

**Example prompts:**
- "Help me plan my work day"
- "What tasks should I prioritize?"
- "Create a schedule for this project"
- "How can I organize these tasks?"

---

### 🌟 Motivation Mode
**Best for:** Encouragement, dealing with setbacks, celebrating wins

**Personality:**
- Uplifting and encouraging
- Celebrates your progress
- Empathetic during challenges
- Focuses on positive reinforcement

**Example prompts:**
- "I'm feeling unmotivated"
- "Let's review my progress this week"
- "I'm struggling with [challenge]"
- "Help me stay positive"

---

### 🎯 Focus Mode
**Best for:** Deep work sessions, avoiding distractions, staying on track

**Personality:**
- Direct and concise
- Helps maintain concentration
- Gives clear next steps
- Minimizes distractions

**Example prompts:**
- "I need to focus for the next 2 hours"
- "What's the single most important thing right now?"
- "Keep me on track"
- "I'm getting distracted, what should I do?"

---

## 📋 Task Management

Comprehensive task tracking and organization:

### Task Properties
- **Title**: Clear, actionable description
- **Description**: Additional details and notes
- **Priority**: Low, Medium, High, Urgent
- **Status**: To Do, In Progress, Completed, Cancelled
- **Due Date**: Optional deadlines
- **Tags**: Custom categorization
- **Created/Completed dates**: Automatic tracking

### Task Views
- **Active tasks**: Current to-dos and in-progress items
- **Today's tasks**: Due today
- **Upcoming**: Next 7 days
- **Overdue**: Past due date
- **By priority**: Filter by urgency
- **By tag**: Custom categories

### Task Actions
- Add new tasks with full details
- Mark tasks complete
- Update priorities and due dates
- Delete or cancel tasks
- View detailed task information
- Clear completed tasks

---

## 👤 User Profile & Personalization

Tell Nomi about yourself for more personalized assistance:

### Profile Information
- **Name**: How Nomi addresses you
- **Interests**: Topics you care about
- **Work Style**: How you prefer to work
- **Daily Routine**: Your typical schedule
- **Goals**: Long-term objectives
- **Habits**: Things you're tracking

### Preferences
- **Emoji Level**: none, minimal, moderate, lots
- **Response Length**: concise, balanced, detailed
- **Default Mode**: Your preferred starting mode

### Why Personalize?
- More relevant suggestions
- Better understanding of your context
- Tailored advice based on your style
- Reminders that fit your schedule
- Conversation that feels more natural

---

## 💾 Memory & Context

Nomi remembers your conversations and preferences:

### What Nomi Remembers
- **Recent conversations**: Last 50 messages
- **Your tasks**: All task history and status
- **Your profile**: Interests, style, routine
- **Completion stats**: Progress tracking

### Data Storage
All data is stored locally on your computer:
- `data/conversation.json` - Chat history
- `data/tasks.json` - All tasks
- `data/user_profile.json` - Your profile

### Privacy
- Your data never leaves your computer except for API calls
- Only messages go to Claude (via Anthropic API)
- No cloud sync or external storage
- You control all your data

---

## 📊 Statistics & Insights

Track your productivity with built-in analytics:

### Available Stats
- **Total tasks**: All time count
- **Completion rate**: Percentage completed
- **Active tasks**: Current workload
- **Overdue items**: Tasks past due
- **Today's agenda**: Due today
- **Upcoming work**: Next 7 days

### Use Stats To:
- Measure productivity trends
- Identify bottlenecks
- Celebrate progress
- Adjust workload
- Set realistic goals

---

## 💡 Smart Features

### Contextual Awareness
- Knows the current time and day
- Understands your daily rhythm
- Adapts to your energy levels
- References past conversations

### Natural Language
- No need for specific commands
- Talk naturally like with a friend
- Nomi understands intent
- Flexible phrasing works

### Mood Detection
- Picks up on emotional cues
- Adjusts tone accordingly
- Offers support when needed
- Celebrates wins with you

### Proactive Suggestions
- Reminds about overdue tasks
- Suggests priorities
- Recommends breaks
- Encourages healthy habits

---

## 🛠️ Command Reference

### In-Chat Commands
| Command | Purpose |
|---------|---------|
| `/help` | Show command list |
| `/mode` | Change interaction mode |
| `/tasks` | Open task manager |
| `/profile` | View/edit profile |
| `/stats` | Show statistics |
| `/clear` | Clear conversation history |
| `/exit` | Quit Nomi |

### Terminal Commands
```bash
# Start interactive chat
python nomi.py

# Quick message
python nomi.py "your message here"

# Open specific feature
python nomi.py --tasks
python nomi.py --profile
python nomi.py --stats

# Set mode
python nomi.py --mode [chatbot|assistant|motivation|focus]

# Combined
python nomi.py --mode focus "What's my top priority?"
```

---

## 🎨 Customization Options

### Personality Tuning
Adjust through your profile preferences:
- Response style (concise ↔ detailed)
- Emoji usage (none ↔ lots)
- Default interaction mode
- Tone preferences (coming soon)

### Workflow Integration
- Morning planning routines
- Evening reflection habits
- Mid-day check-ins
- Weekly reviews
- Goal setting sessions

### Custom Tags
Create your own task categories:
- Project names
- Work vs personal
- Energy levels (deep work, light work)
- Contexts (home, office, anywhere)

---

## 🚀 Use Case Examples

### Morning Planning
```
Mode: Assistant
"Good morning Nomi! Help me plan today. I have meetings at 10 and 2."
```

### Feeling Overwhelmed
```
Mode: Motivation
"I have 20 tasks and don't know where to start. Help!"
```

### Deep Work Session
```
Mode: Focus
"I have 3 hours for deep work. What should I tackle first?"
```

### Quick Check-in
```
Mode: Chatbot
"How's my week looking? Any overdue tasks?"
```

### End of Day Reflection
```
Mode: Motivation
"Let's review today. I completed 5 tasks and felt pretty productive."
```

### Project Breakdown
```
Mode: Assistant
"I need to launch a website. Help me break this into tasks."
```

---

## 🎯 Best Practices

### Daily Routine
1. **Morning**: Check in (Assistant mode)
2. **Work blocks**: Use Focus mode
3. **Breaks**: Switch to Chatbot mode
4. **Stuck moments**: Motivation mode
5. **Evening**: Reflect and plan tomorrow

### Task Hygiene
- Clear, action-oriented titles
- Set realistic due dates
- Use priorities consistently
- Review and update regularly
- Archive completed tasks weekly

### Profile Maintenance
- Update interests as they change
- Refine your work style description
- Track new goals
- Update daily routine seasonally
- Review preferences monthly

### Effective Communication
- Be specific with requests
- Share context when needed
- Express how you're feeling
- Ask follow-up questions
- Give feedback (helps Nomi learn your style)

---

## 🔮 Coming Soon

Features in development:
- Web interface
- Mobile app
- Calendar integration
- Recurring tasks
- Habit streaks
- Data export
- Team features
- Voice interaction
- Custom personality templates

---

**Nomi grows with you. The more you use it, the better it understands your needs! 🤖💙**

