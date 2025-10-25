"""Configuration management for Nomi Agent."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project paths
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

# API Configuration - Supports both Anthropic Claude and Azure OpenAI
AI_PROVIDER = os.getenv("AI_PROVIDER", "azure").lower()  # "anthropic" or "azure"

# Anthropic API Configuration
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Azure OpenAI Configuration
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-05-01-preview")

# Validation
if AI_PROVIDER == "anthropic" and not ANTHROPIC_API_KEY:
    print("⚠️  Warning: AI_PROVIDER is 'anthropic' but ANTHROPIC_API_KEY not set.")
elif AI_PROVIDER == "azure" and not all([AZURE_OPENAI_KEY, AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT]):
    print("⚠️  Warning: AI_PROVIDER is 'azure' but Azure OpenAI credentials not fully configured.")

# User Configuration
USER_NAME = os.getenv("USER_NAME", "User")
USER_TIMEZONE = os.getenv("USER_TIMEZONE", "America/Los_Angeles")

# Nomi Configuration
NOMI_MODEL = "claude-sonnet-4-20250514"  # Latest Claude model
MAX_CONVERSATION_HISTORY = 50  # Keep last N messages

# File paths
MEMORY_FILE = DATA_DIR / "memory.json"
TASKS_FILE = DATA_DIR / "tasks.json"
CONVERSATION_FILE = DATA_DIR / "conversation.json"
USER_PROFILE_FILE = DATA_DIR / "user_profile.json"

