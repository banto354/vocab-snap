"""アプリ全体の設定を1箇所に集約する。
環境変数と .env ファイルから読み込み、型検証まで pydantic-settings に任せる。"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # env_file: .env を自動で読み込む（os.getenv と違い明示的なload不要）
    # extra="ignore": .env に未定義の変数があってもエラーにせず無視する
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # 環境変数 CORS_ALLOW_ORIGINS を読む（大文字小文字は区別されない）。
    # カンマ区切り文字列のまま持ち、リスト化は利用側で行う（責務を分けるため）
    cors_allow_origins: str = "http://localhost:3000"

    # 環境変数 DATABASE_URL を読む。デフォルトはプロジェクト直下の SQLite ファイル
    database_url: str = "sqlite:///./vocab_snap.db"


# アプリ全体で使い回す単一インスタンス。import した各所はこれを参照する
settings = Settings()