"""ON DELETE CASCADE の動作確認用スクリプト（使い捨て・テストではない）。
Word を削除したとき、紐づく Meaning も一緒に消えるかを手動で確認する。"""

from app.db import SessionLocal
from app.models import Meaning, Word

with SessionLocal() as session:
    # 実行のたびにクリーンな状態から始める
    session.query(Meaning).delete()
    session.query(Word).delete()
    session.commit()

    # 1. Word 1件 + Meaning 2件を INSERT
    word = Word(word="apple")
    session.add(word)
    session.commit()

    meaning1 = Meaning(word_id=word.id, definition="a fruit", sort_order=0)
    meaning2 = Meaning(word_id=word.id, definition="a tech company", sort_order=1)
    session.add_all([meaning1, meaning2])
    session.commit()

    # 2. INSERT 直後の件数
    print(
        "after insert:",
        f"words={session.query(Word).count()}",
        f"meanings={session.query(Meaning).count()}",
    )

    # 3. selected_meaning_id をセット
    word.selected_meaning_id = meaning1.id
    session.commit()

    # 4. Word を削除
    session.delete(word)
    session.commit()

    # 5. 削除後の件数（CASCADE が効いていれば 0, 0）
    print(
        "after delete:",
        f"words={session.query(Word).count()}",
        f"meanings={session.query(Meaning).count()}",
    )
