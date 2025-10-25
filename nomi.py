#!/usr/bin/env python3
"""
Nomi - Your Personal AI Companion and Assistant
Main CLI interface
"""

import sys
import argparse
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown
from rich import box

from nomi_core import NomiCore
from task_manager import TaskManager, TaskStatus, TaskPriority
from user_profile import UserProfile
import config

console = Console()

class NomiCLI:
    """Main CLI interface for Nomi."""
    
    def __init__(self):
        self.nomi = NomiCore()
        self.tasks = TaskManager()
        self.profile = UserProfile()
        self.current_mode = self.profile.get_profile().get("preferences", {}).get("default_mode", "chatbot")
    
    def welcome(self):
        """Display welcome message."""
        user_name = self.profile.get_profile().get("name", "User")
        current_time = datetime.now().strftime("%I:%M %p")
        
        # Greeting based on time of day
        hour = datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        
        welcome_text = f"""
[bold cyan]✨ Nomi - Your Personal AI Companion[/bold cyan]

{greeting}, {user_name}! 👋
It's {current_time}. I'm here to help make your day smoother and more meaningful.

[dim]Current mode: {self.current_mode}[/dim]
"""
        console.print(Panel(welcome_text, border_style="cyan", box=box.ROUNDED))
        
        # Show quick stats if there are tasks
        stats = self.tasks.get_stats()
        if stats["total"] > 0:
            self._show_quick_overview()
    
    def _show_quick_overview(self):
        """Show a quick overview of tasks and reminders."""
        stats = self.tasks.get_stats()
        today_tasks = self.tasks.get_today_tasks()
        overdue = self.tasks.get_overdue_tasks()
        
        overview = f"📊 Quick Overview:\n"
        overview += f"   • {stats['todo']} tasks to do"
        overview += f" • {stats['in_progress']} in progress"
        overview += f" • {stats['completed']} completed\n"
        
        if overdue:
            overview += f"   [red]⚠️  {len(overdue)} overdue task(s)[/red]\n"
        if today_tasks:
            overview += f"   [yellow]📅 {len(today_tasks)} task(s) due today[/yellow]\n"
        
        console.print(overview)
    
    def chat_mode(self):
        """Interactive chat mode with Nomi."""
        console.print("\n[bold green]💬 Chat Mode[/bold green]")
        console.print("[dim]Talk to Nomi naturally. Type 'exit' to quit, '/help' for commands.[/dim]\n")
        
        while True:
            try:
                user_input = Prompt.ask("[bold blue]You[/bold blue]")
                
                if not user_input.strip():
                    continue
                
                # Check for natural exit phrases (without slash)
                if user_input.lower().strip() in ["exit", "quit", "bye", "goodbye", "q"]:
                    console.print("\n[cyan]👋 Thanks for chatting! See you later![/cyan]")
                    break
                
                # Handle commands (with slash)
                if user_input.startswith("/"):
                    if self._handle_command(user_input):
                        continue
                    else:
                        break
                
                # Get Nomi's response
                console.print("\n[bold magenta]Nomi[/bold magenta] is thinking...", end="\r")
                response = self.nomi.chat(
                    user_input, 
                    mode=self.current_mode, 
                    user_profile=self.profile.get_profile()
                )
                
                # Display response
                console.print("[bold magenta]Nomi[/bold magenta]:", end=" ")
                console.print(response)
                console.print()
                
            except KeyboardInterrupt:
                console.print("\n\n[yellow]Chat paused. Type 'exit' to quit or continue chatting.[/yellow]")
            except EOFError:
                break
    
    def _handle_command(self, command: str) -> bool:
        """Handle special commands. Returns True to continue, False to exit."""
        cmd = command.lower().strip()
        
        if cmd in ["/exit", "/quit", "/q"]:
            return False
        
        elif cmd == "/help":
            self._show_commands()
        
        elif cmd == "/clear":
            if Confirm.ask("Clear conversation history?"):
                self.nomi.clear_conversation()
                console.print("[green]✓[/green] Conversation cleared!")
        
        elif cmd == "/mode":
            self._change_mode()
        
        elif cmd == "/tasks":
            self.show_tasks()
        
        elif cmd == "/profile":
            self.show_profile()
        
        elif cmd == "/stats":
            self.show_stats()
        
        else:
            console.print(f"[red]Unknown command: {command}[/red]")
            console.print("[dim]Type /help to see available commands[/dim]")
        
        return True
    
    def _show_commands(self):
        """Show available commands."""
        commands = Table(title="Available Commands", box=box.SIMPLE)
        commands.add_column("Command", style="cyan")
        commands.add_column("Description", style="white")
        
        commands.add_row("/help", "Show this help message")
        commands.add_row("/mode", "Change interaction mode")
        commands.add_row("/tasks", "View and manage tasks")
        commands.add_row("/profile", "View/edit your profile")
        commands.add_row("/stats", "View task statistics")
        commands.add_row("/clear", "Clear conversation history")
        commands.add_row("/exit, /quit", "Exit Nomi")
        
        console.print(commands)
    
    def _change_mode(self):
        """Change the current interaction mode."""
        modes = ["chatbot", "assistant", "motivation", "focus"]
        
        console.print("\n[bold]Available Modes:[/bold]")
        for i, mode in enumerate(modes, 1):
            marker = "→" if mode == self.current_mode else " "
            console.print(f"{marker} {i}. {mode}")
        
        choice = Prompt.ask("\nSelect mode (1-4)", choices=["1", "2", "3", "4"])
        self.current_mode = modes[int(choice) - 1]
        console.print(f"[green]✓[/green] Switched to {self.current_mode} mode!")
    
    def show_tasks(self):
        """Show and manage tasks."""
        while True:
            console.print("\n[bold cyan]📋 Task Manager[/bold cyan]")
            
            # Show tasks
            active_tasks = self.tasks.get_tasks(status=TaskStatus.TODO.value)
            in_progress = self.tasks.get_tasks(status=TaskStatus.IN_PROGRESS.value)
            
            if not active_tasks and not in_progress:
                console.print("[dim]No active tasks. You're all caught up! 🎉[/dim]")
            else:
                # Create task table
                table = Table(box=box.ROUNDED)
                table.add_column("ID", style="dim")
                table.add_column("Title", style="bold")
                table.add_column("Priority", style="cyan")
                table.add_column("Status", style="yellow")
                table.add_column("Due", style="magenta")
                
                for task in in_progress + active_tasks:
                    due = task.due_date.split("T")[0] if task.due_date else "-"
                    priority_color = {
                        "urgent": "red",
                        "high": "yellow",
                        "medium": "white",
                        "low": "dim"
                    }.get(task.priority, "white")
                    
                    table.add_row(
                        task.id[-8:],
                        task.title,
                        f"[{priority_color}]{task.priority}[/{priority_color}]",
                        task.status,
                        due
                    )
                
                console.print(table)
            
            # Task actions
            console.print("\n[dim]Actions: [a]dd, [c]omplete, [d]elete, [v]iew, [b]ack[/dim]")
            action = Prompt.ask("What would you like to do?", choices=["a", "c", "d", "v", "b"])
            
            if action == "a":
                self._add_task_interactive()
            elif action == "c":
                self._complete_task_interactive()
            elif action == "d":
                self._delete_task_interactive()
            elif action == "v":
                self._view_task_interactive()
            elif action == "b":
                break
    
    def _add_task_interactive(self):
        """Add a task interactively."""
        title = Prompt.ask("\n[bold]Task title[/bold]")
        description = Prompt.ask("Description (optional)", default="")
        priority = Prompt.ask("Priority", choices=["low", "medium", "high", "urgent"], default="medium")
        
        has_due = Confirm.ask("Set due date?", default=False)
        due_date = None
        if has_due:
            due_str = Prompt.ask("Due date (YYYY-MM-DD)")
            try:
                # Validate date format
                datetime.strptime(due_str, "%Y-%m-%d")
                due_date = due_str + "T23:59:59"
            except:
                console.print("[red]Invalid date format. Skipping due date.[/red]")
        
        task = self.tasks.add_task(title, description, priority, due_date)
        console.print(f"\n[green]✓[/green] Task added: {task.title}")
    
    def _complete_task_interactive(self):
        """Mark a task as complete."""
        task_id_short = Prompt.ask("\nTask ID (last 8 chars)")
        
        # Find matching task
        for task in self.tasks.tasks:
            if task.id.endswith(task_id_short):
                self.tasks.update_task(task.id, status=TaskStatus.COMPLETED.value)
                console.print(f"[green]✓[/green] Completed: {task.title} 🎉")
                return
        
        console.print("[red]Task not found[/red]")
    
    def _delete_task_interactive(self):
        """Delete a task."""
        task_id_short = Prompt.ask("\nTask ID (last 8 chars)")
        
        for task in self.tasks.tasks:
            if task.id.endswith(task_id_short):
                if Confirm.ask(f"Delete '{task.title}'?"):
                    self.tasks.delete_task(task.id)
                    console.print("[green]✓[/green] Task deleted")
                return
        
        console.print("[red]Task not found[/red]")
    
    def _view_task_interactive(self):
        """View task details."""
        task_id_short = Prompt.ask("\nTask ID (last 8 chars)")
        
        for task in self.tasks.tasks:
            if task.id.endswith(task_id_short):
                details = f"""
[bold]{task.title}[/bold]

[dim]Description:[/dim] {task.description or 'None'}
[dim]Priority:[/dim] {task.priority}
[dim]Status:[/dim] {task.status}
[dim]Created:[/dim] {task.created_at.split('T')[0]}
[dim]Due:[/dim] {task.due_date.split('T')[0] if task.due_date else 'None'}
[dim]Tags:[/dim] {', '.join(task.tags) if task.tags else 'None'}
"""
                console.print(Panel(details, border_style="cyan"))
                return
        
        console.print("[red]Task not found[/red]")
    
    def show_profile(self):
        """Show user profile."""
        profile = self.profile.get_profile()
        
        profile_text = f"""
[bold cyan]👤 Your Profile[/bold cyan]

[bold]Name:[/bold] {profile.get('name', 'User')}

[bold]Interests:[/bold]
{chr(10).join(f'  • {i}' for i in profile.get('interests', [])) or '  [dim]None set[/dim]'}

[bold]Work Style:[/bold] {profile.get('work_style', '[dim]Not set[/dim]')}

[bold]Daily Routine:[/bold] {profile.get('daily_routine', '[dim]Not set[/dim]')}

[bold]Active Goals:[/bold]
{chr(10).join(f'  • {g["text"]}' for g in profile.get('goals', []) if not g.get('achieved')) or '  [dim]None set[/dim]'}

[bold]Preferences:[/bold]
  • Default mode: {profile.get('preferences', {}).get('default_mode', 'chatbot')}
  • Response length: {profile.get('preferences', {}).get('response_length', 'balanced')}
"""
        
        console.print(Panel(profile_text, border_style="cyan", box=box.ROUNDED))
        
        if Confirm.ask("\nWould you like to edit your profile?", default=False):
            self._edit_profile()
    
    def _edit_profile(self):
        """Edit user profile."""
        console.print("\n[bold]Profile Editor[/bold]")
        console.print("[dim]Press Enter to skip any field[/dim]\n")
        
        work_style = Prompt.ask("Work style", default="")
        if work_style:
            self.profile.update(work_style=work_style)
        
        daily_routine = Prompt.ask("Daily routine", default="")
        if daily_routine:
            self.profile.update(daily_routine=daily_routine)
        
        if Confirm.ask("Add interests?", default=False):
            while True:
                interest = Prompt.ask("Interest (or 'done')")
                if interest.lower() == "done":
                    break
                self.profile.add_interest(interest)
        
        console.print("[green]✓[/green] Profile updated!")
    
    def show_stats(self):
        """Show statistics."""
        stats = self.tasks.get_stats()
        
        stats_table = Table(title="📊 Your Statistics", box=box.ROUNDED)
        stats_table.add_column("Metric", style="cyan")
        stats_table.add_column("Value", style="bold")
        
        stats_table.add_row("Total Tasks", str(stats["total"]))
        stats_table.add_row("Completed", f"[green]{stats['completed']}[/green]")
        stats_table.add_row("In Progress", f"[yellow]{stats['in_progress']}[/yellow]")
        stats_table.add_row("To Do", str(stats["todo"]))
        stats_table.add_row("Overdue", f"[red]{stats['overdue']}[/red]")
        stats_table.add_row("Completion Rate", f"{stats['completion_rate']:.1f}%")
        
        console.print(stats_table)
    
    def quick_chat(self, message: str):
        """Send a single message to Nomi (non-interactive)."""
        response = self.nomi.chat(
            message, 
            mode=self.current_mode, 
            user_profile=self.profile.get_profile()
        )
        console.print(f"\n[bold magenta]Nomi:[/bold magenta] {response}\n")

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Nomi - Your Personal AI Companion")
    parser.add_argument("message", nargs="*", help="Send a quick message to Nomi")
    parser.add_argument("--mode", choices=["chatbot", "assistant", "motivation", "focus"],
                       help="Set interaction mode")
    parser.add_argument("--tasks", action="store_true", help="Open task manager")
    parser.add_argument("--profile", action="store_true", help="View profile")
    parser.add_argument("--stats", action="store_true", help="View statistics")
    
    args = parser.parse_args()
    
    cli = NomiCLI()
    
    # Set mode if specified
    if args.mode:
        cli.current_mode = args.mode
    
    # Handle specific commands
    if args.tasks:
        cli.welcome()
        cli.show_tasks()
    elif args.profile:
        cli.welcome()
        cli.show_profile()
    elif args.stats:
        cli.welcome()
        cli.show_stats()
    elif args.message:
        # Quick message mode
        cli.quick_chat(" ".join(args.message))
    else:
        # Interactive mode
        cli.welcome()
        cli.chat_mode()
    
    console.print("\n[cyan]👋 See you later! Take care![/cyan]\n")

if __name__ == "__main__":
    main()

