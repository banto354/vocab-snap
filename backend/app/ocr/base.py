"""OCRエンジンの共通インターフェース。具体的な実装（Vision API等）はこれを継承する。"""

import abc


# abstractmethod にすることで、サブクラスが extract_words を実装し忘れた場合に
# インスタンス化の時点でエラーにできる（型システムで実装漏れを防ぐ）
class OcrEngine(abc.ABC):
    @abc.abstractmethod
    def extract_words(self, image: bytes) -> list[str]:
        """画像バイト列を受け取り、抽出した単語を返す。
        正規化（小文字化・記号除去・重複排除）は呼び出し側の責務で、ここでは行わない。"""
        ...
