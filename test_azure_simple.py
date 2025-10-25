#!/usr/bin/env python3
"""
Simple test script for Azure OpenAI integration with Nomi
Run this after installing requirements: pip install -r requirements.txt
"""

import sys
import os

def print_header(text):
    print("\n" + "="*60)
    print(text)
    print("="*60)

def print_step(step_num, text):
    print(f"\n[Step {step_num}] {text}")
    print("-" * 60)

def test_imports():
    """Test if all required packages are installed."""
    print_step(1, "Testing imports...")
    
    try:
        import openai
        print("✓ openai package installed")
    except ImportError:
        print("✗ openai package not found")
        print("  Run: pip install openai")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✓ python-dotenv installed")
    except ImportError:
        print("✗ python-dotenv not found")
        print("  Run: pip install python-dotenv")
        return False
    
    print("\n✓ All imports successful!")
    return True

def test_configuration():
    """Test if Azure OpenAI is properly configured."""
    print_step(2, "Testing Azure OpenAI configuration...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    provider = os.getenv("AI_PROVIDER", "azure")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    key = os.getenv("AZURE_OPENAI_KEY")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-05-01-preview")
    
    print(f"AI_PROVIDER: {provider}")
    print(f"AZURE_OPENAI_ENDPOINT: {endpoint}")
    print(f"AZURE_OPENAI_KEY: {key[:8]}..." if key else "AZURE_OPENAI_KEY: Not set")
    print(f"AZURE_OPENAI_DEPLOYMENT: {deployment}")
    print(f"AZURE_OPENAI_API_VERSION: {api_version}")
    
    if not all([endpoint, key, deployment]):
        print("\n✗ Azure OpenAI configuration incomplete!")
        print("  Check your .env file has all required credentials.")
        return False
    
    print("\n✓ Azure OpenAI is properly configured!")
    return True

def test_connection():
    """Test if we can connect to Azure OpenAI."""
    print_step(3, "Testing connection to Azure OpenAI...")
    
    try:
        from openai import AzureOpenAI
        from dotenv import load_dotenv
        load_dotenv()
        
        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_KEY"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-05-01-preview"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
        )
        
        print("Sending test request to Azure OpenAI...")
        
        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'Connection successful!' if you can read this."}
            ],
            max_tokens=50,
            temperature=0.7
        )
        
        message = response.choices[0].message.content
        
        print(f"\n✓ Response received from Azure OpenAI:")
        print(f"  {message}")
        return True
        
    except Exception as e:
        print(f"\n✗ Connection failed: {e}")
        return False

def test_nomi_chat():
    """Test Nomi's chat functionality with Azure OpenAI."""
    print_step(4, "Testing Nomi chat with Azure OpenAI...")
    
    try:
        from nomi_core import NomiCore
        
        print("Initializing Nomi...")
        nomi = NomiCore()
        
        print(f"Provider: {nomi.provider}")
        print(f"Client: {type(nomi.client).__name__}")
        
        if not nomi.client:
            print("\n✗ Nomi client not initialized!")
            print("  Check your .env configuration.")
            return False
        
        print("\nSending test message to Nomi...")
        test_message = "Hi Nomi! Introduce yourself in one sentence."
        
        response = nomi.chat(test_message, mode="chatbot")
        
        print("\n--- Test Conversation ---")
        print(f"You: {test_message}")
        print(f"\nNomi: {response}")
        print("-------------------------")
        
        if response.startswith("⚠️") or response.startswith("😔"):
            print("\n✗ Nomi returned an error response")
            return False
        
        print("\n✓ Nomi chat working perfectly!")
        return True
        
    except Exception as e:
        print(f"\n✗ Nomi chat failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_modes():
    """Test different Nomi modes."""
    print_step(5, "Testing different Nomi modes...")
    
    try:
        from nomi_core import NomiCore
        
        nomi = NomiCore()
        modes = ["chatbot", "assistant", "motivation", "focus"]
        
        for mode in modes:
            print(f"\nTesting {mode} mode...")
            response = nomi.chat(f"Hi in {mode} mode!", mode=mode)
            
            if response and not response.startswith("⚠️") and not response.startswith("😔"):
                print(f"  ✓ {mode} mode works")
                print(f"  Response: {response[:80]}...")
            else:
                print(f"  ⚠ {mode} mode returned error: {response[:50]}...")
            
            # Clear for next test
            nomi.clear_conversation()
        
        print("\n✓ All modes tested!")
        return True
        
    except Exception as e:
        print(f"\n✗ Mode testing failed: {e}")
        return False

def main():
    """Run all tests."""
    print_header("🧪 Nomi Azure OpenAI Integration Test")
    print("\nThis will test your Azure OpenAI setup with Nomi.")
    print("Make sure you've installed requirements: pip install -r requirements.txt")
    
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
            
            if not result:
                print(f"\n⚠ Test '{name}' failed. Stopping here.")
                break
                
        except Exception as e:
            print(f"\n✗ Test '{name}' crashed: {e}")
            results.append((name, False))
            break
    
    # Summary
    print_header("Test Summary")
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:10} {name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n" + "="*60)
        print("🎉 All tests passed!")
        print("="*60)
        print("\nYour Nomi is ready to use with Azure OpenAI!")
        print("Run: python nomi.py")
        return 0
    else:
        print("\n" + "="*60)
        print("⚠️  Some tests failed")
        print("="*60)
        print("\nPlease check:")
        print("1. pip install -r requirements.txt")
        print("2. .env file has correct Azure credentials")
        print("3. Azure OpenAI deployment is active")
        return 1

if __name__ == "__main__":
    sys.exit(main())

