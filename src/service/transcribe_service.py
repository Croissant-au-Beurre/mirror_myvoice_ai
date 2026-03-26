import whisper
import pyaudio
import wave, tempfile, os


class TranscribeService:
    def __init__(self):
        # 2. Whisperで文字起こし（日本語）
        self.whisper_model = whisper.load_model("small")  # smallが日本語に最適

    def transcribe(self, audio, sr):
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            with wave.open(f.name, 'wb') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(audio.tobytes())
            result = self.whisper_model.transcribe(f.name, language="ja")
        os.unlink(f.name)
        return result["text"]
