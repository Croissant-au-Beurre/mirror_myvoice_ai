# mirror_myvoice_ai
用AI镜像自己的声音来和自己对话

# 环境准备

```bash
sudo apt install portaudio19-dev

pip install openai-whisper pyaudio sounddevice numpy anthropic

git clone https://github.com/fishaudio/fish-speech
cd fish-speech
pip install -e .

winget install Ollama.Ollama

安装完之后，启动：

ollama serve

ollama run llama3

性能不佳用这个↓
ollama run llama3:8b
```
