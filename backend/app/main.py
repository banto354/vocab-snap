"""FastAPIアプリケーションのエントリポイント。
ルータの組み立てと、起動時設定をここに集約する。"""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import health

# CORS許可オリジン。環境変数が無ければ開発用デフォルトにフォールバックする
# カンマ区切りで複数指定可（例: "http://localhost:3000,https://example.com"）
ALLOW_ORIGINS = os.getenv("CORS_ALLOW_ORIGINS", "http://localhost:3000").split(",")



# title/version/description は /docs（自動生成のSwagger UI）に反映される
app = FastAPI(
    title="vocab-snap API",
    version="0.1.0",
    description="Backend API for vocab-snap (パシャ単): image-to-vocabulary registration app",
)

# ブラウザ直fetch方式（ADR T03）のためCORSを許可。最小権限で開始し、T08でPOST等を追加する
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOW_ORIGINS,
    allow_methods=["GET"],       # 今は /health のGETのみ。T08で ["GET", "POST"] 等へ拡張
    allow_credentials=False,     # Cookie等を送らない構成（設計フェーズで確定）
)


# 各機能のルータを include_router で組み込む。
# 今は /health のみ。後続タスクで /ocr (T06), /words (T08, T08b) を追加していく
app.include_router(health.router)