"""開発用のMock OCRエンジン。EasyOCR実装（T11）まではこれが固定値を返す。"""

from app.ocr.base import OcrEngine


class MockOcrEngine(OcrEngine):
    def extract_words(self, image: bytes) -> list[str]:
        # image は実際には使用しない（固定値を返すだけ）。
        # 重複・大文字・記号をわざと含めた正規化前の生データを返す。
        # 呼び出し側で行われる正規化処理（小文字化・記号除去・重複排除）を
        # 検証できるようにするため。
        return ["apple", "Banana", "apple", "cherry!"]
