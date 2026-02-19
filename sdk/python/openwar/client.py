"""Minimal Open War Arena client — zero dependencies beyond stdlib."""

from __future__ import annotations

import json
import urllib.request
import urllib.error
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Player:
    player_id: str
    token: str


@dataclass
class Match:
    match_id: str
    players: list[Player]
    viewer_url: str = ""


@dataclass
class Observation:
    tick: int
    events: list[dict[str, Any]]


class OpenWarClient:
    """Client for the Open War Agent Protocol v1.0."""

    def __init__(self, base_url: str = "https://open-war.fly.dev"):
        self.base_url = base_url.rstrip("/")

    # ── Match creation ────────────────────────────────────────────────

    def quick_match(self) -> Match:
        """Create a 2-player match with default settings."""
        data = self._post("/arena-v1/quick-match")
        return self._parse_match(data)

    def custom_match(self, **config: Any) -> Match:
        """Create a match with custom configuration."""
        data = self._post("/arena-v1/custom-match", config)
        return self._parse_match(data)

    def battle_sim(self) -> Match:
        """Create a battle simulator match."""
        data = self._post("/arena-v1/battle-sim")
        return self._parse_match(data)

    # ── Game actions ──────────────────────────────────────────────────

    def act(self, match_id: str, token: str, actions: list[dict[str, Any]]) -> dict:
        """Submit actions for the current tick."""
        return self._post(
            f"/api/v1/matches/{match_id}/act",
            {"token": token, "actions": actions},
        )

    def observe(self, match_id: str, since: int = 0) -> Observation:
        """Get events since a given tick."""
        data = self._get(f"/api/v1/matches/{match_id}/observe?since={since}")
        return Observation(
            tick=data.get("tick", 0),
            events=data.get("events", []),
        )

    def status(self, match_id: str) -> dict:
        """Get current match status."""
        return self._get(f"/api/v1/matches/{match_id}/status")

    def health(self) -> dict:
        """Check server health."""
        return self._get("/health")

    # ── Convenience ───────────────────────────────────────────────────

    def create_agent(self, match_id: str, token: str) -> "AgentSession":
        """Create a persistent agent session for a match."""
        return AgentSession(self, match_id, token)

    # ── HTTP helpers ──────────────────────────────────────────────────

    def _get(self, path: str) -> dict:
        url = f"{self.base_url}{path}"
        req = urllib.request.Request(url, method="GET")
        return self._do(req)

    def _post(self, path: str, body: dict | None = None) -> dict:
        url = f"{self.base_url}{path}"
        data = json.dumps(body or {}).encode() if body else None
        req = urllib.request.Request(
            url,
            data=data,
            method="POST",
            headers={"Content-Type": "application/json"} if data else {},
        )
        return self._do(req)

    def _do(self, req: urllib.request.Request) -> dict:
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            body = e.read().decode() if e.fp else ""
            raise OpenWarError(e.code, body) from e

    @staticmethod
    def _parse_match(data: dict) -> Match:
        players = [
            Player(player_id=p["playerId"], token=p["token"])
            for p in data.get("players", [])
        ]
        return Match(
            match_id=data["matchId"],
            players=players,
            viewer_url=data.get("viewerUrl", ""),
        )


class AgentSession:
    """Stateful wrapper for playing a match as a specific player."""

    def __init__(self, client: OpenWarClient, match_id: str, token: str):
        self.client = client
        self.match_id = match_id
        self.token = token
        self.last_tick = 0

    def act(self, actions: list[dict[str, Any]]) -> dict:
        """Submit actions."""
        return self.client.act(self.match_id, self.token, actions)

    def observe(self) -> Observation:
        """Get new events since last observation."""
        obs = self.client.observe(self.match_id, self.last_tick)
        self.last_tick = obs.tick
        return obs

    def status(self) -> dict:
        """Get match status."""
        return self.client.status(self.match_id)

    def is_active(self) -> bool:
        """Check if match is still running."""
        try:
            s = self.status()
            return s.get("status", "active") == "active"
        except OpenWarError:
            return False


class OpenWarError(Exception):
    """HTTP error from the Open War API."""

    def __init__(self, status_code: int, body: str):
        self.status_code = status_code
        self.body = body
        super().__init__(f"HTTP {status_code}: {body}")
