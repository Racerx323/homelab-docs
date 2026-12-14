"""Start standalone CBM and restore watches for registered workspace repositories."""

import hashlib
import json
import os
from pathlib import Path
import re
import signal
import sqlite3
import subprocess
import sys
import time
from contextlib import closing, contextmanager

CBM = Path.home() / ".local/bin/codebase-memory-mcp"
ROOT = Path(os.environ["CBM_ALLOWED_ROOT"])
CACHE = Path(os.environ["CBM_CACHE_DIR"])


def mode():
    result = subprocess.run(
        [CBM, "daemon", "status"], capture_output=True, text=True, timeout=15
    )
    match = re.search(r"daemon: active \((permanent|session-managed)\)", result.stdout)
    return match[1] if match else None


def start():
    waiting = False
    while True:
        current = mode()
        if current is None:
            subprocess.run([CBM, "daemon", "start"], check=True, timeout=45)
            current = mode()
        if current != "session-managed":
            break
        if not waiting:
            print("Waiting for CBM clients to disconnect. Checking every 60 seconds.")
            waiting = True
        time.sleep(60)
    if current != "permanent":
        raise RuntimeError("permanent mode unconfirmed")
    print("Permanent CBM daemon active")
    return 0


def timeout_handler(*_):
    raise TimeoutError("MCP request timed out")


@contextmanager
def session(root):
    client = subprocess.Popen(
        [CBM], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
    )
    sequence = 0

    def rpc(method, params, notify=False):
        nonlocal sequence
        sequence += 1
        message = dict(jsonrpc="2.0", method=method, params=params)
        if not notify:
            message["id"] = sequence
        signal.alarm(120)
        try:
            client.stdin.write(json.dumps(message) + "\n")
            client.stdin.flush()
            if notify:
                return
            for line in client.stdout:
                reply = json.loads(line)
                if reply.get("id") == sequence:
                    if "error" in reply:
                        raise RuntimeError(f"{method} RPC failed")
                    return reply["result"]
            raise RuntimeError(f"connection closed during {method}")
        finally:
            signal.alarm(0)

    def call(name, **arguments):
        result = rpc("tools/call", dict(name=name, arguments=arguments))
        if result.get("isError"):
            raise RuntimeError(f"{name} failed")
        return json.loads(result["content"][0]["text"])

    try:
        rpc("initialize", dict(protocolVersion="2025-03-26", capabilities={},
                               clientInfo=dict(name="cbm-startup", version="1")))
        rpc("notifications/initialized", {}, notify=True)
        yield call
    finally:
        client.stdin.close()
        try:
            client.wait(timeout=10)
        except subprocess.TimeoutExpired:
            client.kill()
            client.wait()
            raise
        finally:
            client.stdout.close()


def projects(call):
    rows = []
    while True:
        page = call("list_projects", format="json", offset=len(rows), limit=100)
        rows.extend(page["projects"])
        if not page["has_more"]:
            if len(rows) != page["total"]:
                raise RuntimeError("registry changed during enumeration")
            return rows
        if not page["projects"] or page["next_offset"] != len(rows):
            raise RuntimeError("invalid registry pagination")


def validate(name, path):
    root = Path(path)
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        raise ValueError("invalid project name")
    if (root.parent != ROOT or root.name.startswith(".") or
            str(root.resolve(strict=True)) != path):
        raise ValueError("expected a canonical workspace child")
    git = root / ".git"
    if git.is_symlink() or not git.is_dir():
        raise ValueError("expected an independent Git checkout")
    top = subprocess.check_output(
        ["/usr/bin/git", "-C", root, "rev-parse", "--show-toplevel"],
        text=True, timeout=10
    ).strip()
    if top != path:
        raise ValueError("Git root differs from registry")
    return root


def drift(name, root, generation):
    # CBM 0.13.0 stores SHA-256 for indexed sources plus virtual inputs.
    db = CACHE / (name + ".db")
    if db.resolve(strict=True) != db:
        raise ValueError("unexpected cache path")
    with closing(sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)) as conn:
        conn.execute("BEGIN")
        identity = conn.execute(
            "SELECT root_path, indexed_at FROM projects WHERE name=?", (name,)
        ).fetchone()
        if identity != (str(root), generation):
            raise RuntimeError("cache identity or generation changed")
        for rel, expected in conn.execute(
            "SELECT rel_path, sha256 FROM file_hashes WHERE project=?", (name,)
        ):
            if rel.startswith(".codebase-memory/.semantic-input/"):
                continue
            path = root / rel
            if not path.is_relative_to(root) or path.resolve() != path:
                raise ValueError("unsafe indexed path")
            if not path.is_file():
                return True
            with path.open("rb") as source:
                if hashlib.file_digest(source, "sha256").hexdigest() != expected:
                    return True
    return False


def status(call, name, root):
    data = call("index_status", project=name, format="json", diagnostics="none")
    if data["project"] != name or data["root_path"] != str(root):
        raise ValueError("index identity mismatch")
    return data


def verify(call, name, root):
    started = time.monotonic()
    refreshed = False
    while True:
        data = status(call, name, root)
        watch = data["watch"]
        if not watch["watched"]:
            raise RuntimeError(f"unwatched: {watch.get('reason', 'unknown')}")
        scanned = watch["strategy"] == "git" and watch.get("last_scan_at")
        if data["status"] == "ready" and scanned:
            if not drift(name, root, data["indexed_at"]):
                print(f"{name} git scan={scanned} indexed={data['indexed_at']} "
                      f"refresh={refreshed}")
                return
            if refreshed:
                raise RuntimeError("source drift after refresh")
            # Give the Git watcher time to publish its own refresh first.
            if time.monotonic() - started >= 15:
                print(f"{name} indexed source changed, refreshing once")
                result = call("index_repository", repo_path=str(root),
                              mode="full", persistence=False)
                if result.get("status") != "indexed" or result.get("project") != name:
                    raise RuntimeError("refresh failed or returned another project")
                refreshed = True
                continue
        if time.monotonic() - started >= 60:
            raise TimeoutError("Git scan or index readiness timeout")
        time.sleep(1)


def register():
    if mode() != "permanent":
        raise RuntimeError("registration requires permanent CBM")
    pending = {}
    failures = 0
    with session(ROOT) as call:
        rows = projects(call)
        if not rows:
            raise RuntimeError("no registered projects")
        for row in rows:
            name = row["name"]
            try:
                root = validate(name, row["root_path"])
                if name in pending or root in pending.values():
                    raise ValueError("duplicate registered project")
                if not status(call, name, root)["watch"]["watched"]:
                    with session(root) as child:
                        status(child, name, root)
                pending[name] = root
            except Exception as exc:
                print(f"{name!r} registration: {exc}", file=sys.stderr)
                failures += 1
        for name, root in pending.items():
            try:
                verify(call, name, root)
            except Exception as exc:
                print(f"{name!r} verification: {exc}", file=sys.stderr)
                failures += 1
    print(f"registered={len(rows)} verified={len(rows)-failures} failures={failures}")
    if mode() != "permanent":
        raise RuntimeError("daemon lost permanent mode during registration")
    return int(bool(failures))


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, timeout_handler)
    sys.exit({"start": start, "register": register}[sys.argv[1]]())
