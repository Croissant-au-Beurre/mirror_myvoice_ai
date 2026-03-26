from usecase.my_voice_ai_usecase import MyVoiceAiUsecase

class MirrorMyvoiceAiController:
    def handle(self):
        usecase = MyVoiceAiUsecase()
        usecase.handle()
