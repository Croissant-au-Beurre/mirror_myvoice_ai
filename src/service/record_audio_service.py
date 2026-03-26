import whisper
import pyaudio
import sounddevice as sd
import numpy as np
import anthropic
import wave, tempfile, os


class RecordAudioService:
    # 1. 録音
    def record_audio(self, duration=5, sr=16000):
        input("🎙️ 按 Enter 开始录音...")

        print("録音中...（再按 Enter 结束）")
        audio = sd.rec(int(60 * sr), samplerate=sr, channels=1, dtype='int16')

        input()  # 等你按 Enter
        sd.stop()

        return audio, sr
