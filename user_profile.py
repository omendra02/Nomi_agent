"""User profile and personalization."""

import json
from typing import Dict, List, Optional
from datetime import datetime
import config

class UserProfile:
    """Manage user preferences and profile information."""
    
    def __init__(self):
        self.profile: Dict = {
            "name": config.USER_NAME,
            "interests": [],
            "work_style": "",
            "daily_routine": "",
            "preferences": {
                "emoji_level": "moderate",  # none, minimal, moderate, lots
                "response_length": "balanced",  # concise, balanced, detailed
                "default_mode": "chatbot"
            },
            "goals": [],
            "habits": [],
            "notes": "",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        self.load_profile()
    
    def update(self, **kwargs):
        """Update profile fields."""
        for key, value in kwargs.items():
            if key in self.profile:
                self.profile[key] = value
            elif key in self.profile.get("preferences", {}):
                self.profile["preferences"][key] = value
        
        self.profile["updated_at"] = datetime.now().isoformat()
        self.save_profile()
    
    def add_interest(self, interest: str):
        """Add an interest."""
        if interest not in self.profile["interests"]:
            self.profile["interests"].append(interest)
            self.save_profile()
    
    def remove_interest(self, interest: str):
        """Remove an interest."""
        if interest in self.profile["interests"]:
            self.profile["interests"].remove(interest)
            self.save_profile()
    
    def add_goal(self, goal: str):
        """Add a goal."""
        self.profile["goals"].append({
            "text": goal,
            "created_at": datetime.now().isoformat(),
            "achieved": False
        })
        self.save_profile()
    
    def add_habit(self, habit: str):
        """Add a habit to track."""
        self.profile["habits"].append({
            "name": habit,
            "created_at": datetime.now().isoformat(),
            "streak": 0
        })
        self.save_profile()
    
    def get_profile(self) -> Dict:
        """Get the full profile."""
        return self.profile
    
    def load_profile(self):
        """Load profile from file."""
        if config.USER_PROFILE_FILE.exists():
            try:
                with open(config.USER_PROFILE_FILE, 'r') as f:
                    loaded = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    self.profile.update(loaded)
            except Exception:
                pass
    
    def save_profile(self):
        """Save profile to file."""
        try:
            with open(config.USER_PROFILE_FILE, 'w') as f:
                json.dump(self.profile, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save profile: {e}")
    
    def reset_profile(self):
        """Reset profile to defaults."""
        self.profile = {
            "name": config.USER_NAME,
            "interests": [],
            "work_style": "",
            "daily_routine": "",
            "preferences": {
                "emoji_level": "moderate",
                "response_length": "balanced",
                "default_mode": "chatbot"
            },
            "goals": [],
            "habits": [],
            "notes": "",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        self.save_profile()

