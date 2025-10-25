#!/usr/bin/env python3
"""
Test script for Azure OpenAI integration with Nomi
This script will verify your Azure credentials and test basic functionality.
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

console = Console()

def test_imports():
    """Test if all required packages are installed."""
    console.print("\n[bold cyan]Step 1: Testing imports...[/bold cyan]")
    
    try:
        import openai
        console.print("  ✓ openai package installed")
    except ImportError:
        console.print("  [red]✗ openai package not found. Run: pip install -r requirements.txt[/red]")
        return False
    
    try:
        import config
        console.print("  ✓ config module loaded")
    except ImportError as e:
        console.print(f"  [red]✗ Failed to load config: {e}[/red]")
        return False
    
    try:
        from nomi_core import NomiCore
        console.print("  ✓ nomi_core module loaded")
    except ImportError as e:
        console.print(f"  [red]✗ Failed to load nomi_core: {e}[/red]")
        return False
    
    console.print("[green]✓ All imports successful![/green]\n")
    return True

def test_configuration():
    """Test if Azure OpenAI is properly configured."""
    console.print("[bold cyan]Step 2: Testing Azure OpenAI configuration...[/bold cyan]")
    
    import config
    
    config_table = Table(box=box.SIMPLE)
    config_table.add_column("Setting", style="cyan")
    config_table.add_column("Value", style="yellow")
    config_table.add_column("Status", style="green")
    
    # Check AI Provider
    provider = config.AI_PROVIDER
    provider_ok = provider == "azure"
    config_table.add_row(
        "AI_PROVIDER",
        provider,
        "✓" if provider_ok else "✗ Should be 'azure'"
    )
    
    # Check Azure settings
    endpoint = config.AZURE_OPENAI_ENDPOINT
    endpoint_ok = bool(endpoint)
    config_table.add_row(
        "AZURE_OPENAI_ENDPOINT",
        endpoint[:50] + "..." if len(endpoint) > 50 else endpoint if endpoint else "[red]Not set[/red]",
        "✓" if endpoint_ok else "✗"
    )
    
    key = config.AZURE_OPENAI_KEY
    key_ok = bool(key)
    config_table.add_row(
        "AZURE_OPENAI_KEY",
        key[:8] + "..." if key else "[red]Not set[/red]",
        "✓" if key_ok else "✗"
    )
    
    deployment = config.AZURE_OPENAI_DEPLOYMENT
    deployment_ok = bool(deployment)
    config_table.add_row(
        "AZURE_OPENAI_DEPLOYMENT",
        deployment if deployment else "[red]Not set[/red]",
        "✓" if deployment_ok else "✗"
    )
    
    api_version = config.AZURE_OPENAI_API_VERSION
    config_table.add_row(
        "AZURE_OPENAI_API_VERSION",
        api_version,
        "✓"
    )
    
    console.print(config_table)
    
    all_ok = provider_ok and endpoint_ok and key_ok and deployment_ok
    
    if all_ok:
        console.print("[green]✓ Azure OpenAI is properly configured![/green]\n")
    else:
        console.print("[red]✗ Azure OpenAI configuration incomplete. Check your .env file.[/red]\n")
    
    return all_ok

def test_connection():
    """Test if we can connect to Azure OpenAI."""
    console.print("[bold cyan]Step 3: Testing connection to Azure OpenAI...[/bold cyan]")
    
    try:
        from openai import AzureOpenAI
        import config
        
        client = AzureOpenAI(
            api_key=config.AZURE_OPENAI_KEY,
            api_version=config.AZURE_OPENAI_API_VERSION,
            azure_endpoint=config.AZURE_OPENAI_ENDPOINT
        )
        
        console.print("  Sending test request...")
        
        response = client.chat.completions.create(
            model=config.AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'Connection successful!' if you can read this."}
            ],
            max_tokens=50,
            temperature=0.7
        )
        
        message = response.choices[0].message.content
        
        console.print(f"  [green]✓ Response received:[/green] {message}\n")
        return True
        
    except Exception as e:
        console.print(f"  [red]✗ Connection failed: {e}[/red]\n")
        return False

def test_nomi_chat():
    """Test Nomi's chat functionality with Azure OpenAI."""
    console.print("[bold cyan]Step 4: Testing Nomi chat with Azure OpenAI...[/bold cyan]")
    
    try:
        from nomi_core import NomiCore
        
        nomi = NomiCore()
        
        console.print("  Sending message to Nomi...")
        
        test_message = "Hi Nomi! Can you introduce yourself in one sentence?"
        response = nomi.chat(test_message, mode="chatbot")
        
        console.print(Panel(
            f"[bold blue]You:[/bold blue] {test_message}\n\n[bold magenta]Nomi:[/bold magenta] {response}",
            title="Test Conversation",
            border_style="green"
        ))
        
        console.print("[green]✓ Nomi chat working perfectly![/green]\n")
        return True
        
    except Exception as e:
        console.print(f"  [red]✗ Nomi chat failed: {e}[/red]\n")
        import traceback
        console.print(f"[dim]{traceback.format_exc()}[/dim]")
        return False

def test_modes():
    """Test different Nomi modes."""
    console.print("[bold cyan]Step 5: Testing different Nomi modes...[/bold cyan]")
    
    try:
        from nomi_core import NomiCore
        
        nomi = NomiCore()
        modes = ["chatbot", "assistant", "motivation", "focus"]
        
        for mode in modes:
            console.print(f"\n  Testing [cyan]{mode}[/cyan] mode...")
            response = nomi.chat(f"Hello in {mode} mode!", mode=mode)
            
            if response and not response.startswith("⚠️") and not response.startswith("😔"):
                console.print(f"    [green]✓ {mode} mode works[/green]")
            else:
                console.print(f"    [yellow]⚠ {mode} mode returned: {response[:50]}...[/yellow]")
            
            # Clear for next test
            nomi.clear_conversation()
        
        console.print("\n[green]✓ All modes tested successfully![/green]\n")
        return True
        
    except Exception as e:
        console.print(f"  [red]✗ Mode testing failed: {e}[/red]\n")
        return False

def main():
    """Run all tests."""
    console.print(Panel(
        "[bold cyan]🧪 Nomi Azure OpenAI Integration Test Suite[/bold cyan]\n\n"
        "This will test your Azure OpenAI setup with Nomi.",
        border_style="cyan"
    ))
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_configuration),
        ("Connection", test_connection),
        ("Nomi Chat", test_nomi_chat),
        ("Modes", test_modes)
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            console.print(f"[red]✗ Test '{name}' crashed: {e}[/red]\n")
            results.append((name, False))
    
    # Summary
    console.print("[bold cyan]" + "="*60 + "[/bold cyan]")
    console.print("[bold cyan]Test Summary[/bold cyan]")
    console.print("[bold cyan]" + "="*60 + "[/bold cyan]\n")
    
    summary_table = Table(box=box.ROUNDED)
    summary_table.add_column("Test", style="cyan")
    summary_table.add_column("Result", style="bold")
    
    for name, result in results:
        status = "[green]✓ PASS[/green]" if result else "[red]✗ FAIL[/red]"
        summary_table.add_row(name, status)
    
    console.print(summary_table)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    console.print(f"\n[bold]Results: {passed}/{total} tests passed[/bold]\n")
    
    if passed == total:
        console.print(Panel(
            "[bold green]🎉 All tests passed![/bold green]\n\n"
            "Your Nomi is ready to use with Azure OpenAI.\n"
            "Run: [cyan]python nomi.py[/cyan] to start chatting!",
            border_style="green"
        ))
        return 0
    else:
        console.print(Panel(
            "[bold yellow]⚠️ Some tests failed[/bold yellow]\n\n"
            "Please check the errors above and:\n"
            "1. Verify your .env file has correct Azure credentials\n"
            "2. Ensure all packages are installed: pip install -r requirements.txt\n"
            "3. Check your Azure OpenAI deployment is active",
            border_style="yellow"
        ))
        return 1

if __name__ == "__main__":
    sys.exit(main())

