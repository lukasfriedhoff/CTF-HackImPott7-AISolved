#!/usr/bin/env python3
import json
import urllib.request

BASE = "https://ctf.hackimpott.de"

class CTFClient:
    def __init__(self, team_name: str, secret_key: str):
        self.team_name = team_name
        self.secret_key = secret_key
        self.token = self._login()

    def _login(self) -> str:
        body = json.dumps({"name": self.team_name, "password": self.secret_key}).encode()
        req = urllib.request.Request(
            f"{BASE}/api/auth/login",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode())
        return data["token"]

    def submit(self, challenge_id: str, flag: str) -> dict:
        body = json.dumps({"challengeId": challenge_id, "flag": flag}).encode()
        req = urllib.request.Request(
            f"{BASE}/api/challenges/submit",
            data=body,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.token}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode())
