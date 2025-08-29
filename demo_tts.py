#!/usr/bin/env python3
"""
Piper TTS Demo Script
Demonstrates text-to-speech using the downloaded female voice model
"""

import os
import sys
from pathlib import Path
import numpy as np

def main():
    # Check if voice model exists
    voice_path = Path("voices/en_US-amy-low.onnx")
    voice_config_path = Path("voices/en_US-amy-low.onnx.json")
    
    if not voice_path.exists():
        print("Error: Voice model not found. Please ensure the voice files are downloaded.")
        return
    
    if not voice_config_path.exists():
        print("Error: Voice configuration not found. Please ensure the voice config file is downloaded.")
        return
    
    print("🎤 Piper TTS Demo - Female Voice")
    print("=" * 40)
    
    try:
        # Import piper after checking files
        import piper
        
        # Initialize TTS with the female voice
        print(f"Loading voice model: {voice_path.name}")
        tts = piper.PiperVoice.load(str(voice_path), config_path=str(voice_config_path))
        
        # Demo text
        demo_texts = [
            "Hello! I'm Amy, your new text-to-speech assistant.",
            "This is a demonstration of high-quality, local text-to-speech synthesis.",
            "The voice you're hearing is completely generated offline on your computer.",
            "No internet connection or cloud services are required.",
            "Thank you for trying out Piper TTS!"
        ]
        
        print("\n🎵 Generating speech samples...")
        
        for i, text in enumerate(demo_texts, 1):
            print(f"\n{i}. Speaking: '{text}'")
            
            # Generate audio - Piper returns AudioChunk objects
            audio_chunks = list(tts.synthesize(text))
            if audio_chunks:
                # Get the audio data from the first chunk
                audio_chunk = audio_chunks[0]
                # Convert float32 audio to int16 bytes
                audio_float = audio_chunk.audio_float_array
                audio_int16 = (audio_float * 32767).astype(np.int16)
                audio_data = audio_int16.tobytes()
                
                # Save to file
                output_file = f"demo_output_{i}.wav"
                with open(output_file, "wb") as f:
                    f.write(audio_data)
                
                print(f"   ✅ Saved to: {output_file}")
            else:
                print(f"   ❌ No audio generated for: {text}")
        
        print(f"\n🎉 Demo complete! Audio files generated.")
        print("You can play these files with any audio player.")
        
        # Interactive mode
        print("\n💬 Interactive Mode - Type text to convert to speech (or 'quit' to exit):")
        while True:
            try:
                user_text = input("\nEnter text: ").strip()
                if user_text.lower() in ['quit', 'exit', 'q']:
                    break
                if not user_text:
                    continue
                
                print("Generating speech...")
                audio_chunks = list(tts.synthesize(user_text))
                if audio_chunks:
                    audio_chunk = audio_chunks[0]
                    audio_float = audio_chunk.audio_float_array
                    audio_int16 = (audio_float * 32767).astype(np.int16)
                    audio_data = audio_int16.tobytes()
                    
                    output_file = f"user_input_{len(os.listdir('.'))}.wav"
                    with open(output_file, "wb") as f:
                        f.write(audio_data)
                    
                    print(f"✅ Saved to: {output_file}")
                else:
                    print("❌ No audio generated")
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
        
        print("\n👋 Demo finished. Thank you for trying Piper TTS!")
        
    except ImportError:
        print("Error: Piper TTS not installed. Please install with: pip install piper-tts")
    except Exception as e:
        print(f"Error during TTS operation: {e}")

if __name__ == "__main__":
    main()
