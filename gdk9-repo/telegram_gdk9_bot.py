#!/usr/bin/env python3
"""GDK9 Telegram Bot (Polling)

Gamified tokenization / vector-competition bot built on GDK9.

Env:
  TELEGRAM_BOT_TOKEN=... (required)
Optional:
  GDK9_BOT_STATE=./gdk9_bot_state.json
"""

from __future__ import annotations

import json
import os
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from gdk9_pipeline import GDk9Pipeline, PipelineConfig
from gdk9_program import GDK9


API_BASE = "https://api.telegram.org"
DEFAULT_STATE_PATH = "gdk9_bot_state.json"


@dataclass
class BotConfig:
    token: str
    state_path: str
    poll_interval: float = 1.2
    request_timeout: int = 40


def _api_url(token: str, method: str) -> str:
    return f"{API_BASE}/bot{token}/{method}"


def _http_get(url: str, params: Optional[Dict[str, Any]] = None, timeout: int = 30) -> Dict[str, Any]:
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read().decode("utf-8")
    return json.loads(data)


def _http_post(url: str, payload: Dict[str, Any], timeout: int = 30) -> Dict[str, Any]:
    body = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read().decode("utf-8")
    return json.loads(data)


def _load_state(path: str) -> Dict[str, Any]:
    if not os.path.exists(path):
        return {
            "scores": {},
            "battles": 0,
            "last_winner": None,
        }
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_state(path: str, state: Dict[str, Any]) -> None:
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, sort_keys=True)
    os.replace(tmp, path)


def _score_text(kernel: GDK9, text: str) -> Tuple[float, int, int]:
    tokens = kernel._tokenize(text)
    values = kernel.sequence_values(tokens)
    if not values:
        return 0.0, len(tokens), 0
    avg = sum(values) / len(values)
    return avg, len(tokens), len(values)


def _energy_text(text: str) -> int:
    pipeline = GDk9Pipeline()
    context: Dict[str, Any] = {
        "config": PipelineConfig(
            allow_punctuation=False,
            allow_whitespace=False,
            normalize_case=None,
        )
    }
    result = pipeline.run(text, context=context)
    return int(result.get("energy", 0))


def _fmt_score(score: float) -> str:
    return f"{score:.3f}"


def _help_text() -> str:
    return (
        "GDK9 Vector Arena\n"
        "\n"
        "Commands:\n"
        "/start - quick intro\n"
        "/help - this help\n"
        "/tokenize <text> - token counts + energy\n"
        "/vector <text> - vector score summary\n"
        "/battle <text> - compete and earn points\n"
        "/score - your score\n"
        "/leaderboard - top players\n"
        "\n"
        "Tips:\n"
        "- Higher vector score wins battles.\n"
        "- Energy is based on symbol count (no punctuation)."
    )


def _start_text() -> str:
    return (
        "Welcome to GDK9 Vector Arena.\n"
        "Send /battle <text> to compete.\n"
        "Try /vector or /tokenize to inspect your text."
    )


def _safe_text(text: str) -> str:
    return text.replace("\u0000", "")


def _handle_command(
    state: Dict[str, Any],
    user_id: str,
    user_name: str,
    text: str,
) -> str:
    kernel = GDK9()
    parts = text.split(" ", 1)
    cmd = parts[0].lower()
    arg = parts[1].strip() if len(parts) > 1 else ""

    scores = state.setdefault("scores", {})
    if user_id not in scores:
        scores[user_id] = {"name": user_name, "points": 0, "battles": 0}
    else:
        scores[user_id]["name"] = user_name

    if cmd == "/start":
        return _start_text()
    if cmd == "/help":
        return _help_text()
    if cmd == "/score":
        entry = scores[user_id]
        return f"{entry['name']}: {entry['points']} pts, {entry['battles']} battles"

    if cmd == "/leaderboard":
        rows = list(scores.values())
        rows.sort(key=lambda r: (-r.get("points", 0), r.get("name", "")))
        top = rows[:10]
        if not top:
            return "No scores yet. Start a /battle."
        lines = ["Leaderboard"]
        for idx, r in enumerate(top, start=1):
            lines.append(f"{idx}. {r.get('name','?')}: {r.get('points',0)} pts")
        return "\n".join(lines)

    if cmd == "/tokenize":
        if not arg:
            return "Usage: /tokenize <text>"
        energy = _energy_text(arg)
        tokens = len(kernel._tokenize(arg))
        recognized = len(kernel.sequence_values(kernel._tokenize(arg)))
        return (
            "Tokenize Result\n"
            f"Tokens: {tokens}\n"
            f"Recognized: {recognized}\n"
            f"Energy: {energy}"
        )

    if cmd == "/vector":
        if not arg:
            return "Usage: /vector <text>"
        score, tokens, recognized = _score_text(kernel, arg)
        return (
            "Vector Summary\n"
            f"Score: {_fmt_score(score)}\n"
            f"Tokens: {tokens}\n"
            f"Recognized: {recognized}"
        )

    if cmd == "/battle":
        if not arg:
            return "Usage: /battle <text>"
        score, tokens, recognized = _score_text(kernel, arg)
        if recognized == 0:
            return "No recognized symbols. Try A-Z, a-z, 0-9, or F-keys like F5."

        entry = scores[user_id]
        entry["battles"] += 1
        state["battles"] = int(state.get("battles", 0)) + 1

        last_winner = state.get("last_winner")
        base_points = int(round(score * 100))

        if last_winner and last_winner != user_id:
            bonus = 10
        else:
            bonus = 0

        points_earned = base_points + bonus
        entry["points"] += points_earned

        state["last_winner"] = user_id

        return (
            "Battle Result\n"
            f"Score: {_fmt_score(score)}\n"
            f"Tokens: {tokens}\n"
            f"Points Earned: {points_earned} (base {base_points}, bonus {bonus})\n"
            f"Total Points: {entry['points']}"
        )

    return "Unknown command. Try /help."


def _extract_message(update: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    msg = update.get("message") or update.get("edited_message")
    if not msg:
        return None
    text = msg.get("text")
    if not text or not text.startswith("/"):
        return None
    return msg


def _get_updates(config: BotConfig, offset: Optional[int]) -> Dict[str, Any]:
    params = {"timeout": config.request_timeout}
    if offset is not None:
        params["offset"] = offset
    return _http_get(_api_url(config.token, "getUpdates"), params=params, timeout=config.request_timeout + 5)


def _send_message(config: BotConfig, chat_id: int, text: str) -> None:
    payload = {
        "chat_id": chat_id,
        "text": _safe_text(text),
        "parse_mode": "Markdown",
    }
    _http_post(_api_url(config.token, "sendMessage"), payload=payload, timeout=30)


def run_bot(config: BotConfig) -> None:
    state = _load_state(config.state_path)
    offset: Optional[int] = None

    while True:
        try:
            data = _get_updates(config, offset)
            if not data.get("ok"):
                time.sleep(config.poll_interval)
                continue

            updates = data.get("result", [])
            for update in updates:
                offset = update.get("update_id", 0) + 1
                msg = _extract_message(update)
                if not msg:
                    continue

                chat_id = msg["chat"]["id"]
                user = msg.get("from", {})
                user_id = str(user.get("id", "unknown"))
                user_name = user.get("first_name", "Player")
                text = msg.get("text", "")

                reply = _handle_command(state, user_id, user_name, text)
                _send_message(config, chat_id, reply)

            if updates:
                _save_state(config.state_path, state)

        except Exception:
            time.sleep(config.poll_interval)


if __name__ == "__main__":
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit("Missing TELEGRAM_BOT_TOKEN environment variable.")

    state_path = os.getenv("GDK9_BOT_STATE", DEFAULT_STATE_PATH)
    cfg = BotConfig(token=token, state_path=state_path)
    run_bot(cfg)
