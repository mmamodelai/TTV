#!/usr/bin/env python3
"""
Simple Piper TTS Test
"""

import piper

# Load the voice
voice = piper.PiperVoice.load("voices/en_US-amy-low.onnx", config_path="voices/en_US-amy-low.onnx.json")

# Test simple synthesis
print("Testing Piper TTS...")
print("Voice loaded successfully!")

# Try to get info about the voice
print(f"Voice config: {voice.config}")

# Test a simple text
text = "Hello, this is a test."
print(f"Testing with text: '{text}'")

# Try different synthesis methods
try:
    # Method 1: Direct synthesis
    print("Method 1: Direct synthesis")
    result = voice.synthesize(text)
    print(f"Result type: {type(result)}")
    print(f"Result: {result}")
    
    # Method 2: Check if it's iterable
    if hasattr(result, '__iter__'):
        print("Result is iterable, checking items...")
        items = list(result)
        print(f"Number of items: {len(items)}")
        if items:
            print(f"First item type: {type(items[0])}")
            print(f"First item: {items[0]}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
