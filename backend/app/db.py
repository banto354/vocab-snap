"""DB接続の土台。エンジン・セッション・モデル基底クラスを定義する。
モデル定義(models.py)とDIで使うセッション供給関数は、この土台の上に乗る。"""

from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings

# エンジン: DB接続の大元。アプリ起動時に1つだけ作り、使い回す。
# connect_args の check_same_thread=False は SQLite 特有の設定。
# SQLite はデフォルトで「作成したスレッド以外からの接続」を禁じるが、
# FastAPI は複数スレッドでリクエストを捌くため、この制限を外す必要がある。
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},  # SQLite + マルチスレッド用
)


# SQLite は外部キー制約がデフォルトで無効なため、接続ごとに明示的に有効化する。
@event.listens_for(engine, "connect")
def _enable_sqlite_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# セッションファクトリ: 呼ぶたびに新しい Session を生み出す「工場」。
# autocommit/autoflush=False で、いつDBへ書くかを明示的に制御する（暗黙の書き込みを防ぐ）
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


# 全モデルの基底クラス。models.py の各モデルはこれを継承する。
# SQLAlchemy 2.0 スタイルの型注釈ベースのモデル定義に対応する基底
class Base(DeclarativeBase):
    pass