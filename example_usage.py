#!/usr/bin/env python3
"""
Example usage of Nomi components for developers.
This shows how to use Nomi programmatically if you want to build on top of it.
"""

from nomi_core import NomiCore
from task_manager import TaskManager, TaskStatus
from user_profile import UserProfile
from datetime import datetime, timedelta

def demo_chat():
    """Demo: Basic conversation with Nomi."""
    print("=== Demo: Basic Chat ===\n")
    
    nomi = NomiCore()
    
    # Send a message
    response = nomi.chat("Hi Nomi! What can you help me with today?")
    print(f"Nomi: {response}\n")
    
    # Continue conversation (context is maintained)
    response = nomi.chat("I need help organizing my work tasks")
    print(f"Nomi: {response}\n")

def demo_tasks():
    """Demo: Task management."""
    print("=== Demo: Task Management ===\n")
    
    tasks = TaskManager()
    
    # Add some tasks
    task1 = tasks.add_task(
        title="Write project proposal",
        description="Draft the Q4 project proposal",
        priority="high",
        due_date=(datetime.now() + timedelta(days=2)).isoformat(),
        tags=["work", "important"]
    )
    print(f"✓ Added task: {task1.title}")
    
    task2 = tasks.add_task(
        title="Review code PRs",
        description="Review pending pull requests",
        priority="medium",
        tags=["code", "review"]
    )
    print(f"✓ Added task: {task2.title}")
    
    task3 = tasks.add_task(
        title="Team meeting prep",
        priority="urgent",
        due_date=datetime.now().isoformat()  # Due today
    )
    print(f"✓ Added task: {task3.title}\n")
    
    # Get today's tasks
    today_tasks = tasks.get_today_tasks()
    print(f"Tasks due today: {len(today_tasks)}")
    for task in today_tasks:
        print(f"  - {task.title}")
    print()
    
    # Get high priority tasks
    high_priority = tasks.get_tasks(priority="high")
    print(f"High priority tasks: {len(high_priority)}")
    for task in high_priority:
        print(f"  - {task.title}")
    print()
    
    # Mark a task as complete
    tasks.update_task(task1.id, status=TaskStatus.COMPLETED.value)
    print(f"✓ Completed: {task1.title}\n")
    
    # Get statistics
    stats = tasks.get_stats()
    print("Task Statistics:")
    print(f"  Total: {stats['total']}")
    print(f"  Completed: {stats['completed']}")
    print(f"  In Progress: {stats['in_progress']}")
    print(f"  To Do: {stats['todo']}")
    print(f"  Completion Rate: {stats['completion_rate']:.1f}%\n")

def demo_profile():
    """Demo: User profile management."""
    print("=== Demo: User Profile ===\n")
    
    profile = UserProfile()
    
    # Update profile
    profile.update(
        work_style="I prefer focused work in the morning, collaborative work in the afternoon",
        daily_routine="Wake at 7am, work 9-5, exercise at 6pm"
    )
    print("✓ Updated work style and routine")
    
    # Add interests
    profile.add_interest("productivity")
    profile.add_interest("machine learning")
    profile.add_interest("personal development")
    print("✓ Added interests")
    
    # Add goals
    profile.add_goal("Complete Python certification by end of year")
    profile.add_goal("Build a side project using AI")
    print("✓ Added goals")
    
    # Add habits to track
    profile.add_habit("Morning meditation")
    profile.add_habit("Daily journaling")
    print("✓ Added habits to track")
    
    # Display profile
    user_profile = profile.get_profile()
    print("\nCurrent Profile:")
    print(f"  Interests: {', '.join(user_profile['interests'])}")
    print(f"  Goals: {len(user_profile['goals'])} active goals")
    print(f"  Habits tracking: {len(user_profile['habits'])} habits\n")

def demo_modes():
    """Demo: Different interaction modes."""
    print("=== Demo: Interaction Modes ===\n")
    
    nomi = NomiCore()
    profile = UserProfile()
    user_profile = profile.get_profile()
    
    message = "I have a big project deadline coming up"
    
    # Chatbot mode
    print("Mode: Chatbot (friendly conversation)")
    response = nomi.chat(message, mode="chatbot", user_profile=user_profile)
    print(f"Nomi: {response}\n")
    
    # Clear conversation for fresh context
    nomi.clear_conversation()
    
    # Assistant mode
    print("Mode: Assistant (productivity focused)")
    response = nomi.chat(message, mode="assistant", user_profile=user_profile)
    print(f"Nomi: {response}\n")
    
    nomi.clear_conversation()
    
    # Motivation mode
    print("Mode: Motivation (encouragement)")
    response = nomi.chat("I'm feeling overwhelmed", mode="motivation", user_profile=user_profile)
    print(f"Nomi: {response}\n")
    
    nomi.clear_conversation()
    
    # Focus mode
    print("Mode: Focus (stay on track)")
    response = nomi.chat("Help me stay focused for the next hour", mode="focus", user_profile=user_profile)
    print(f"Nomi: {response}\n")

def demo_integrated_workflow():
    """Demo: Integrated workflow combining all features."""
    print("=== Demo: Integrated Workflow ===\n")
    
    nomi = NomiCore()
    tasks = TaskManager()
    profile = UserProfile()
    
    # Start of day
    print("🌅 Morning Check-in")
    response = nomi.chat(
        "Good morning Nomi! What should I focus on today?",
        mode="assistant",
        user_profile=profile.get_profile()
    )
    print(f"Nomi: {response}\n")
    
    # Add tasks based on conversation
    print("📋 Adding tasks for the day...")
    tasks.add_task("Review emails", priority="medium")
    tasks.add_task("Work on presentation", priority="high", due_date=(datetime.now() + timedelta(days=1)).isoformat())
    tasks.add_task("Call client", priority="urgent")
    print(f"✓ Added 3 tasks\n")
    
    # Mid-day check
    print("☀️ Mid-day Focus Check")
    response = nomi.chat(
        "I'm getting distracted. What should I tackle next?",
        mode="focus",
        user_profile=profile.get_profile()
    )
    print(f"Nomi: {response}\n")
    
    # Complete a task
    urgent_tasks = tasks.get_tasks(priority="urgent")
    if urgent_tasks:
        tasks.update_task(urgent_tasks[0].id, status=TaskStatus.COMPLETED.value)
        print(f"✓ Completed: {urgent_tasks[0].title}\n")
    
    # Evening reflection
    print("🌙 Evening Reflection")
    stats = tasks.get_stats()
    response = nomi.chat(
        f"I completed {stats['completed']} tasks today. How did I do?",
        mode="motivation",
        user_profile=profile.get_profile()
    )
    print(f"Nomi: {response}\n")

def main():
    """Run all demos."""
    print("\n" + "="*60)
    print("   NOMI - EXAMPLE USAGE DEMONSTRATIONS")
    print("="*60 + "\n")
    
    try:
        # Uncomment the demos you want to run:
        
        # demo_chat()
        # demo_tasks()
        # demo_profile()
        # demo_modes()
        demo_integrated_workflow()
        
        print("="*60)
        print("Demo complete! Check the code to see how each feature works.")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error running demo: {e}")
        print("\nMake sure you have:")
        print("1. Set up your .env file with ANTHROPIC_API_KEY")
        print("2. Installed all requirements: pip install -r requirements.txt\n")

if __name__ == "__main__":
    main()

