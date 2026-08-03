"""DBモデル定義。db.py の Base を継承し、テーブル構造を Python のクラスとして表現する。
確定スキーマ（ADR T04）: words と meanings の1対多。選択中の語義は FK で表現する。"""

from datetime import datetime

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Word(Base):
    __tablename__ = "words"  # 実際のテーブル名。クラス名(Word)とは別に明示する

    id: Mapped[int] = mapped_column(primary_key=True)

    # 同じ単語の二重登録を防ぐ（AC-11）。UNIQUE 制約はDBレベルで重複を弾く
    word: Mapped[str] = mapped_column(unique=True)

    # 発音記号。辞書が返さないこともあるので NULL 可（型に | None を付ける）
    phonetic: Mapped[str | None]

    # 選択中の語義への参照（F-07）。語義が0件なら選択なし = NULL 可。
    # use_alter=True: 循環FKのため、テーブル作成後に ALTER でこの制約を足す指定
    selected_meaning_id: Mapped[int | None] = mapped_column(
        ForeignKey("meanings.id", use_alter=True)
    )

    # 登録日時（AC-13で新しい順ソートに使う）。DB側で現在時刻を自動セット
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

class Meaning(Base):
    __tablename__ = "meanings"  # 実際のテーブル名。クラス名(Meaning)とは別に明示する

    id: Mapped[int] = mapped_column(primary_key=True)

    word_id: Mapped[int] = mapped_column(ForeignKey("words.id", ondelete="CASCADE"))

    part_of_speech: Mapped[str | None]

    definition: Mapped[str]

    example: Mapped[str | None]

    sort_order: Mapped[int]
 
    # 登録日時（AC-13で新しい順ソートに使う）。DB側で現在時刻を自動セット
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())