import sys
import traceback

from controller.mirror_myvoice_ai_controller import MirrorMyvoiceAiController


class Job:
    @classmethod
    def run(cls):
        try:
            MirrorMyvoiceAiController().handle()
        except Exception:
            exc_type, exc_value, exc_traceback = sys.exc_info()
            # スタックトレースを文字列として取得
            traceback_details = traceback.format_exception(exc_type, exc_value, exc_traceback)
            print("エラーが発生しました:")

            print("".join(traceback_details))
        else:
            print("処理が正常に終了しました。")


if __name__ == "__main__":
    Job.run()
