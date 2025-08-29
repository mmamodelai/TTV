# TTV - Text-to-Voice Toolkit

A powerful, local, open-source text-to-speech system built with **Piper TTS** featuring high-quality female voice synthesis with zero cloud dependencies.

## 🎤 Features

- **100% Offline**: No internet connection required after setup
- **High Quality**: Professional-grade neural voice synthesis
- **Fast Performance**: Real-time text-to-speech conversion
- **Privacy-First**: All processing done locally on your machine
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Easy Setup**: Simple installation and configuration
- **Extensible**: Easy to add more voice models and languages

## 🚀 Quick Start

### Prerequisites
- Python 3.9+ (tested with Python 3.13.3)
- Git
- Windows PowerShell (for Windows users)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/mmamodelai/TTV.git
   cd TTV
   ```

2. **Create virtual environment**
   ```bash
   python -m venv tts_env
   ```

3. **Activate virtual environment**
   ```bash
   # Windows
   .\tts_env\Scripts\Activate.ps1
   
   # macOS/Linux
   source tts_env/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install piper-tts
   ```

5. **Download voice model** (automatically included in repo)
   - Voice model: `en_US-amy-low.onnx` (Amy - US English Female)
   - Configuration: `en_US-amy-low.onnx.json`

## 📖 Usage

### Basic Demo
```bash
# Activate virtual environment first
.\tts_env\Scripts\Activate.ps1

# Run the demo script
python demo_tts.py
```

### Interactive Mode
The demo script includes an interactive mode where you can:
- Convert custom text to speech
- Generate multiple audio samples
- Save audio files in WAV format

### Test Installation
```bash
python test_piper.py
```

## 🎵 Voice Models

### Current Voice
- **Amy** (`en_US-amy-low`): High-quality US English female voice
  - Sample Rate: 16,000 Hz
  - Quality: Low (fast, lightweight)
  - Language: US English
  - Model Size: ~63MB

### Adding More Voices
Piper TTS supports hundreds of voice models in multiple languages:
- **English**: Multiple accents and styles
- **Other Languages**: German, French, Spanish, etc.
- **Quality Variants**: Low, medium, high quality options

Download additional voices from [Hugging Face Piper Voices](https://huggingface.co/rhasspy/piper-voices)

## 🏗️ Architecture

```
TTV/
├── tts_env/                    # Virtual environment
├── voices/                     # Voice models directory
│   ├── en_US-amy-low.onnx     # Female voice model
│   └── en_US-amy-low.onnx.json # Voice configuration
├── demo_tts.py                # Main TTS demonstration script
├── test_piper.py              # TTS testing script
├── update.md                  # Detailed setup documentation
└── README.md                  # This file
```

## 🔧 Technical Details

### Dependencies
- **piper-tts**: Core TTS engine
- **onnxruntime**: Neural network inference
- **numpy**: Audio data processing
- **protobuf**: Configuration parsing

### System Requirements
- **Memory**: ~100MB for model loading
- **Storage**: ~70MB for voice files
- **CPU**: Any modern processor (GPU optional for speed)

## 📚 API Usage

### Basic TTS
```python
import piper

# Load voice model
voice = piper.PiperVoice.load("voices/en_US-amy-low.onnx", 
                             config_path="voices/en_US-amy-low.onnx.json")

# Convert text to speech
audio_chunks = list(voice.synthesize("Hello, world!"))

# Access audio data
if audio_chunks:
    audio_chunk = audio_chunks[0]
    audio_float = audio_chunk.audio_float_array
    # Convert to int16 and save
    audio_int16 = (audio_float * 32767).astype(np.int16)
    audio_data = audio_int16.tobytes()
```

## 🌟 Benefits

### ✅ Advantages
- **Privacy**: No data sent to external servers
- **Cost**: Completely free and open-source
- **Reliability**: Works offline, no service interruptions
- **Customization**: Full control over voice parameters
- **Performance**: Fast local inference

### 🔧 Technical Benefits
- **Lightweight**: Minimal resource usage
- **Scalable**: Easy to add more voice models
- **Maintainable**: Clean, documented code
- **Extensible**: Can be integrated into other applications

## 🚧 Troubleshooting

### Common Issues
1. **Virtual Environment**: Ensure activation before running scripts
2. **Voice Files**: Verify both .onnx and .json files are present
3. **Python Version**: Compatible with Python 3.9-3.13
4. **Dependencies**: All required packages installed in virtual environment

### Verification Commands
```bash
# Check Python version
python --version

# Verify voice files
Get-ChildItem voices/

# Test TTS installation
python -c "import piper; print('Piper TTS installed successfully')"
```

## 🔮 Future Enhancements

- [ ] Additional voice models and languages
- [ ] Batch processing for multiple text files
- [ ] Audio format options (MP3, OGG, FLAC)
- [ ] Voice parameter adjustments (speed, pitch, emphasis)
- [ ] Web interface or API wrapper
- [ ] Real-time audio playback
- [ ] Integration with popular frameworks

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional voice models
- Performance optimizations
- New features and integrations
- Documentation improvements
- Bug fixes and testing

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **Piper TTS**: Core TTS engine by [Rhasspy](https://github.com/rhasspy/piper)
- **Voice Models**: Provided by the Piper Voices community
- **ONNX Runtime**: Neural network inference by Microsoft

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/mmamodelai/TTV/issues)
- **Discussions**: [GitHub Discussions](https://github.com/mmamodelai/TTV/discussions)
- **Documentation**: See `update.md` for detailed setup information

---

*Built with ❤️ for privacy-conscious, local AI applications*
