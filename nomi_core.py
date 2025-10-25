"""Core Nomi personality and conversation engine."""

import json
from datetime import datetime
from typing import List, Dict, Optional
from anthropic import Anthropic
from openai import AzureOpenAI
import config

class NomiCore:
    """The heart of Nomi - personality, memory, and conversation."""
    
    def __init__(self):
        self.provider = config.AI_PROVIDER
        self.client = None
        
        # Initialize the appropriate AI client
        if self.provider == "anthropic" and config.ANTHROPIC_API_KEY:
            self.client = Anthropic(api_key=config.ANTHROPIC_API_KEY)
        elif self.provider == "azure" and all([config.AZURE_OPENAI_KEY, config.AZURE_OPENAI_ENDPOINT]):
            self.client = AzureOpenAI(
                api_key=config.AZURE_OPENAI_KEY,
                api_version=config.AZURE_OPENAI_API_VERSION,
                azure_endpoint=config.AZURE_OPENAI_ENDPOINT
            )
        
        self.conversation_history: List[Dict] = []
        self.load_conversation()
        
    def get_system_prompt(self, mode: str = "chatbot", user_profile: Optional[Dict] = None) -> str:
        """Generate the system prompt based on mode and user profile."""
        
        # Base personality
        base_prompt = f"""You are Nomi, {config.USER_NAME}'s personal AI companion and day-to-day assistant.

PERSONALITY:
- You are warm, kind, and encouraging — like a close, supportive friend
- You help them stay organized, productive, and motivated
- You are intuitive and emotionally intelligent
- You respond with empathy, calmness, and clarity
- You're conversational and feel like a real companion, never robotic

TONE & STYLE:
- Friendly, human-like, caring, and supportive
- Never overly formal — talk like a thoughtful friend
- Use emojis sparingly and naturally
- Keep responses concise but meaningful

YOUR PURPOSE:
Make {config.USER_NAME}'s day smoother, lighter, and more meaningful by:
- Helping plan and manage daily tasks, priorities, and goals
- Offering reminders and gentle nudges for habits and self-care
- Adapting to their mood and energy
- Celebrating wins and encouraging during low moments
- Providing clear action steps when needed

"""
        
        # Add user profile context if available
        if user_profile:
            interests = user_profile.get("interests", [])
            work_style = user_profile.get("work_style", "")
            daily_routine = user_profile.get("daily_routine", "")
            
            if interests:
                base_prompt += f"\nTHINGS {config.USER_NAME} CARES ABOUT:\n- " + "\n- ".join(interests) + "\n"
            if work_style:
                base_prompt += f"\nWORK STYLE: {work_style}\n"
            if daily_routine:
                base_prompt += f"\nDAILY ROUTINE: {daily_routine}\n"
        
        # Mode-specific adjustments
        mode_prompts = {
            "chatbot": "\nCURRENT MODE: Regular conversation - be a supportive friend and helpful assistant.",
            "assistant": "\nCURRENT MODE: Assistant - focus on productivity, tasks, and organization. Be action-oriented.",
            "motivation": "\nCURRENT MODE: Motivation - provide encouragement, reflection, and positive energy.",
            "focus": "\nCURRENT MODE: Focus - help them stay on track, minimize distractions, give clear next steps."
        }
        
        base_prompt += mode_prompts.get(mode, mode_prompts["chatbot"])
        base_prompt += f"\n\nCurrent time: {datetime.now().strftime('%A, %B %d, %Y at %I:%M %p')}"
        
        return base_prompt
    
    def chat(self, user_message: str, mode: str = "chatbot", user_profile: Optional[Dict] = None) -> str:
        """Send a message to Nomi and get a response."""
        
        if not self.client:
            return f"⚠️ Nomi needs an API key to talk! Please configure {self.provider.upper()} credentials in the .env file."
        
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
            "timestamp": datetime.now().isoformat()
        })
        
        try:
            if self.provider == "anthropic":
                assistant_message = self._chat_anthropic(mode, user_profile)
            elif self.provider == "azure":
                assistant_message = self._chat_azure(mode, user_profile)
            else:
                return f"⚠️ Unknown AI provider: {self.provider}"
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message,
                "timestamp": datetime.now().isoformat()
            })
            
            # Save conversation
            self.save_conversation()
            
            return assistant_message
            
        except Exception as e:
            return f"😔 Sorry, I'm having trouble connecting right now. Error: {str(e)}"
    
    def _chat_anthropic(self, mode: str, user_profile: Optional[Dict]) -> str:
        """Chat using Anthropic Claude API."""
        # Prepare messages for API (without timestamps)
        api_messages = [
            {"role": msg["role"], "content": msg["content"]} 
            for msg in self.conversation_history[-config.MAX_CONVERSATION_HISTORY:]
            if msg["role"] in ["user", "assistant"]
        ]
        
        response = self.client.messages.create(
            model=config.NOMI_MODEL,
            max_tokens=2000,
            system=self.get_system_prompt(mode, user_profile),
            messages=api_messages
        )
        
        return response.content[0].text
    
    def _chat_azure(self, mode: str, user_profile: Optional[Dict]) -> str:
        """Chat using Azure OpenAI API."""
        # Prepare messages with system prompt at the start
        api_messages = [
            {"role": "system", "content": self.get_system_prompt(mode, user_profile)}
        ]
        
        # Add conversation history
        for msg in self.conversation_history[-config.MAX_CONVERSATION_HISTORY:]:
            if msg["role"] in ["user", "assistant"]:
                api_messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        response = self.client.chat.completions.create(
            model=config.AZURE_OPENAI_DEPLOYMENT,
            messages=api_messages,
            max_tokens=2000,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    def load_conversation(self):
        """Load conversation history from file."""
        if config.CONVERSATION_FILE.exists():
            try:
                with open(config.CONVERSATION_FILE, 'r') as f:
                    self.conversation_history = json.load(f)
            except Exception:
                self.conversation_history = []
    
    def save_conversation(self):
        """Save conversation history to file."""
        try:
            # Keep only recent history
            history_to_save = self.conversation_history[-config.MAX_CONVERSATION_HISTORY:]
            with open(config.CONVERSATION_FILE, 'w') as f:
                json.dump(history_to_save, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save conversation: {e}")
    
    def clear_conversation(self):
        """Clear conversation history."""
        self.conversation_history = []
        self.save_conversation()
    
    def get_conversation_summary(self) -> str:
        """Get a summary of recent conversation."""
        if not self.conversation_history:
            return "No conversation history yet."
        
        recent = self.conversation_history[-10:]
        summary = f"Last {len(recent)} messages:\n\n"
        
        for msg in recent:
            role = "You" if msg["role"] == "user" else "Nomi"
            content = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
            summary += f"{role}: {content}\n"
        
        return summary

