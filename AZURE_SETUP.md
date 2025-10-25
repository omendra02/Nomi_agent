# 🔷 Azure OpenAI Setup Guide for Nomi

This guide will help you set up Nomi with Azure OpenAI instead of Anthropic's Claude.

## ✅ Your Credentials

Your Azure OpenAI credentials have been configured in the `.env` file:

- **Endpoint**: `https://facets-gpt4.openai.azure.com`
- **Deployment**: `gpt-4o`
- **API Version**: `2024-05-01-preview`
- **Key**: Configured ✓

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd /Users/facets/Documents/Nomi_agent
pip install -r requirements.txt
```

Or if using pip3:
```bash
pip3 install -r requirements.txt
```

### 2. Verify Setup

Run the test script to make sure everything works:

```bash
python3 test_azure_simple.py
```

This will test:
- ✓ Package installation
- ✓ Configuration
- ✓ Azure OpenAI connection
- ✓ Nomi chat functionality
- ✓ All interaction modes

### 3. Start Using Nomi!

```bash
python3 nomi.py
```

## 📋 What's Different with Azure OpenAI?

Nomi now supports **both** Azure OpenAI and Anthropic Claude! You can switch between them by changing the `AI_PROVIDER` setting in your `.env` file.

### Current Configuration (Azure)

```env
AI_PROVIDER=azure
AZURE_OPENAI_ENDPOINT=https://facets-gpt4.openai.azure.com
AZURE_OPENAI_KEY=993c28f047ca45b582d5d1fa01ab0c91
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2024-05-01-preview
```

### To Switch to Anthropic Claude

1. Get an Anthropic API key from https://console.anthropic.com/
2. Update your `.env`:
   ```env
   AI_PROVIDER=anthropic
   ANTHROPIC_API_KEY=your_key_here
   ```

## 🧪 Testing Commands

### Basic Test
```bash
python3 test_azure_simple.py
```

### Quick Chat Test
```bash
python3 nomi.py "Hi Nomi! Can you hear me?"
```

### Interactive Chat
```bash
python3 nomi.py
```

Then try:
- "Tell me about yourself"
- "/mode" to switch modes
- "/tasks" for task management

## 🔧 Technical Details

### Code Changes Made

1. **`config.py`**: Added Azure OpenAI configuration support
2. **`nomi_core.py`**: 
   - Added AzureOpenAI client initialization
   - Added `_chat_azure()` method
   - Auto-detects provider from config
3. **`requirements.txt`**: Added `openai>=1.12.0` package
4. **`.env`**: Configured with your Azure credentials

### Architecture

```
Nomi
├── config.py (reads AI_PROVIDER)
│   ├── AI_PROVIDER=azure → Use Azure OpenAI
│   └── AI_PROVIDER=anthropic → Use Claude
│
└── nomi_core.py
    ├── __init__() → Initializes appropriate client
    ├── chat() → Routes to correct provider
    ├── _chat_azure() → Azure OpenAI implementation
    └── _chat_anthropic() → Anthropic implementation
```

## 💡 Usage Examples

### Morning Planning
```bash
python3 nomi.py --mode assistant "Help me plan my day"
```

### Quick Motivation
```bash
python3 nomi.py --mode motivation "I need encouragement"
```

### Task Management
```bash
python3 nomi.py --tasks
```

### Interactive Session
```bash
python3 nomi.py
# Then just chat naturally!
```

## 🐛 Troubleshooting

### "No module named 'openai'"
```bash
pip3 install openai
```

### "Connection failed"
- Check your internet connection
- Verify endpoint URL is correct
- Ensure API key is valid
- Check Azure OpenAI deployment is running

### "Deployment not found"
- Verify `AZURE_OPENAI_DEPLOYMENT=gpt-4o` matches your Azure deployment name
- Check in Azure Portal that the deployment is active

### Test Configuration
```bash
python3 -c "
from dotenv import load_dotenv
import os
load_dotenv()
print('Provider:', os.getenv('AI_PROVIDER'))
print('Endpoint:', os.getenv('AZURE_OPENAI_ENDPOINT'))
print('Deployment:', os.getenv('AZURE_OPENAI_DEPLOYMENT'))
"
```

## 📊 Performance Notes

### Azure OpenAI (GPT-4o)
- **Model**: GPT-4o (Optimized)
- **Speed**: Very fast responses
- **Cost**: Pay per token
- **Best for**: Production deployments, enterprise use

### Anthropic Claude (Alternative)
- **Model**: Claude Sonnet 4
- **Speed**: Fast, high-quality responses
- **Cost**: Pay per token
- **Best for**: Complex reasoning, detailed analysis

## 🔐 Security Notes

- Your API key is stored in `.env` (not tracked by git)
- All data stored locally in `data/` folder
- Only chat messages sent to Azure (no local files)
- Conversations encrypted in transit (HTTPS)

## ✨ Next Steps

1. **Run the test**: `python3 test_azure_simple.py`
2. **Try a quick chat**: `python3 nomi.py "Hello!"`
3. **Set up your profile**: Use `/profile` command
4. **Add some tasks**: Use `/tasks` command
5. **Explore modes**: Try `/mode` to switch between chatbot/assistant/motivation/focus

---

## 🎯 Quick Reference

| Command | Description |
|---------|-------------|
| `python3 test_azure_simple.py` | Test Azure setup |
| `python3 nomi.py` | Start interactive chat |
| `python3 nomi.py "message"` | Quick message |
| `python3 nomi.py --mode assistant` | Start in assistant mode |
| `python3 nomi.py --tasks` | Open task manager |
| `/help` | Show commands (in chat) |
| `/mode` | Change mode (in chat) |
| `/exit` | Quit (in chat) |

---

**You're all set! Your Nomi is configured with Azure OpenAI. 🚀**

Run `python3 test_azure_simple.py` to verify everything works!

