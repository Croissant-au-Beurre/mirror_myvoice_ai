from service.record_audio_service import RecordAudioService
from service.transcribe_service import TranscribeService
from service.chat_service import ChatService

class MyVoiceAiUsecase:
    def handle(self):
        # 4. メインループ
        record_audio_service = RecordAudioService()
        transcribe_service = TranscribeService()
        chat_service = ChatService()
        while True:
            audio, sr = record_audio_service.record_audio(duration=5)
            text = transcribe_service.transcribe(audio, sr)
            print(f"あなた: {text}")
            reply = chat_service.chat(text)
            print(f"AI: {reply}")
            # ここにTTSを追加（Fish SpeechかElevenLabs）