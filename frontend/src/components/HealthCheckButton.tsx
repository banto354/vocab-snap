"use client"; // useState と onClick を使うため、この境界から先はブラウザで動かす

import { useState } from "react";

// 4状態をユニオン型で表現。boolean を複数持つと「loading かつ success」のような
// あり得ない組み合わせが型として通ってしまうため、状態は1つの変数に集約する
type Status =
  | { phase: "idle" }
  | { phase: "loading" }
  | { phase: "success"; message: string }
  | { phase: "error"; message: string };

export default function HealthCheckButton() {
  const [status, setStatus] = useState<Status>({ phase: "idle" });

  const checkHealth = async () => {
    setStatus({ phase: "loading" });
    try {
      // 環境変数はビルド時に文字列として埋め込まれる（NEXT_PUBLIC_ プレフィックス）
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/health`);

      // fetch は HTTPエラー(404/500)では reject しないため、明示的に判定する
      if (!res.ok) {
        setStatus({ phase: "error", message: `HTTPエラー: ${res.status}` });
        return;
      }

      const data = await res.json(); // 本文の受信とJSON化も非同期なので2回目の await
      setStatus({ phase: "success", message: JSON.stringify(data) });
    } catch (e) {
      // ここに到達するのは通信不成立（サーバ停止・CORSブロック・ネット断）のみ
      setStatus({
        phase: "error",
        message: e instanceof Error ? e.message : "不明なエラー",
      });
    }
  };

  return (
    <div className="flex flex-col items-start gap-2">
      <button
        onClick={checkHealth}
        disabled={status.phase === "loading"} // 二重送信の防止
        className="rounded bg-blue-600 px-4 py-2 text-white disabled:opacity-50"
      >
        API疎通テスト
      </button>

      {status.phase === "loading" && <p>確認中...</p>}
      {status.phase === "success" && (
        <p className="text-green-600">成功: {status.message}</p>
      )}
      {status.phase === "error" && (
        <p className="text-red-600">失敗: {status.message}</p>
      )}
    </div>
  );
}