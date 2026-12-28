"""Expected rejection reasons, file and session identity, and raw file accounting."""
from __future__ import annotations

from dataclasses import dataclass, field
import re
import uuid

import model as m
import recording as rec

RUNTIMES = {
    "3.10.0": "8b92fac3a9f5b3a6d0dba7c7253103453115bf01e3108bec85dc0720f82af1f0",
    "3.11.0": "3b4cb62055c1a67453cb7c0c2fad2909d93619b20136005271034ac978c267da",
}
EXPECTED_TESTS = [
    ["neural.ncpt", "missing neural.ncpt"],
    ["neural.ncpt", "neural session binding"],
    ["run/controller-0.ncpt", "neural session binding"],
    ["run/world-0.ncpt", "initial conditions"],
    ["closed.json", "missing closed.json"],
    ["terminal.json", "missing terminal.json"],
    ["terminal.json", "neural exit"],
    ["direct.json", "direct spike counts"],
    ["direct.json", "pending by step"],
    ["drive.json", "replay inputs"],
    ["run/summary.json", "loop summaries"],
    ["verified.json", "verification report"],
    ["summary-exit.json", "external exit"],
    ["trajectory", "trajectory length"],
    ["trajectory", "logged trajectory"],
    [0, "exact initialization"],
    [2, "fusion history"],
    [5, "decision rule"],
    [6, "recorded physics"],
]
BASE = {
    "filter position": 1,
    "filter velocity": 3,
    "innovation": 1,
    "innovation covariance": 1,
    "squared normalized innovation": 1,
}
MISSING = {**BASE, "filter position": 4, "track state": 21}


def check_examples(actual, version, examples):
    m.need(set(actual) == {"tests", "cleanup", "version", "examples"}, "early fields")
    rec.same(actual["version"], version, "adverse version")
    rec.same(actual["tests"], EXPECTED_TESTS, "early outcomes")
    rec.same(actual["cleanup"], "deliberate close failure", "cleanup control")
    rec.same(actual["examples"], examples, "adverse examples")


def check_phase(phase, evaluation):
    m.need(set(phase) == {"inputs", "summary", "receipts"}, "phase fields")
    summary = phase["summary"]
    m.need(set(summary) == {"maxima", "phase", "stream", "tests", "totals"}, "summary fields")
    rec.same(summary["tests"], [BASE, MISSING, BASE] if evaluation else [BASE], "filter controls")
    size = summary["phase"]["raw_bytes"]
    m.need(type(size) is int and 0 < size < 40*2**30, "recording budget")


@dataclass
class Ledger:
    """Reject reuse within or between sessions, phases, versions and builds."""

    sessions: set[str] = field(default_factory=set)
    files: set[str] = field(default_factory=set)

    def add(self, item):
        m.need(set(item) == {"result", "requests", "sessions", "sha256"}, "receipt fields")
        rec.same(item["requests"], [304, 303, 304], "request counts")
        m.need(type(item["sessions"]) is list and type(item["sha256"]) is list and
               len(item["sessions"]) == len(item["sha256"]) == 3, "recording counts")
        for session, digest in zip(item["sessions"], item["sha256"], strict=True):
            m.need(isinstance(session, str) and
                   re.fullmatch(r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}", session)
                   and uuid.UUID(session).int and session not in self.sessions, "session identity")
            m.need(isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest)
                   and digest != "0"*64, "file identity")
            m.need(digest not in self.files, "repeated file")
            self.sessions.add(session)
            self.files.add(digest)

    def require(self, n):
        m.need(len(self.sessions) == len(self.files) == n, "identity coverage")


def raw_bytes(root, summary, count):
    """Repeat collect.phase's accounting for the files inside the episode directories."""
    sizes = [sum(f.stat().st_size for f in (root/f"{i:03d}").rglob("*") if f.is_file())
             for i in range(count)]
    m.need(all(sizes) and sum(sizes) == summary["phase"]["raw_bytes"], "raw byte count")
