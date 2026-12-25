#!/usr/bin/env python3
"""MiniDuck 网页仿真台的本机服务（aiohttp）。

无需安装 Node.js：只要在仓库目录运行过 ``uv sync``，直接执行：

    uv run python web_sim/scripts/serve.py

默认监听 ``http://0.0.0.0:4173``，同时提供：
- 静态仿真台页面（``/`` -> ``index.html``，``/remote`` -> ``remote.html``）；
- 手机遥控 WebSocket 房间中继（``/ws/remote?room=<id>&role=sim|controller``）。
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from aiohttp import WSMsgType, web

DEFAULT_DIST = Path(__file__).resolve().parent.parent / "dist"

EXTRA_MIME = {
    ".html": "text/html; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".mjs": "application/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
    ".wasm": "application/wasm",
    ".onnx": "application/octet-stream",
    ".bin": "application/octet-stream",
    ".glb": "model/gltf-binary",
    ".stl": "model/stl",
    ".wav": "audio/wav",
    ".png": "image/png",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".woff": "font/woff",
    ".woff2": "font/woff2",
    ".ttf": "font/ttf",
}


def clean_room(raw: str | None) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]", "", (raw or "default").strip())[:24]
    return cleaned or "default"


@dataclass
class Room:
    """一个房间：仿真台页面与遥控它的手机。"""

    sims: set[web.WebSocketResponse] = field(default_factory=set)
    controllers: set[web.WebSocketResponse] = field(default_factory=set)


async def send(targets: set[web.WebSocketResponse], text: str) -> None:
    for target in list(targets):
        try:
            await target.send_str(text)
        except ConnectionError:                # 对方刚断开，它自己的连接会负责退出房间
            continue


def build_app(dist_dir: Path) -> web.Application:
    dist_dir = dist_dir.resolve()
    rooms: dict[str, Room] = defaultdict(Room)
    app = web.Application()

    async def announce(name: str) -> None:
        """把房间里的人数告诉每一端；没有人的房间随即删除。"""
        room = rooms[name]
        peers = {"type": "peers", "sims": len(room.sims), "controllers": len(room.controllers)}
        await send(room.sims | room.controllers, json.dumps(peers))
        if not room.sims and not room.controllers:
            rooms.pop(name, None)

    async def handle_ws_remote(request: web.Request) -> web.WebSocketResponse:
        name = clean_room(request.query.get("room"))
        ws = web.WebSocketResponse(heartbeat=20.0)
        await ws.prepare(request)
        room = rooms[name]
        mine, others = room.controllers, room.sims
        if request.query.get("role") == "sim":
            mine, others = others, mine
        mine.add(ws)
        try:
            await announce(name)
            async for msg in ws:
                if msg.type == WSMsgType.TEXT:
                    await send(others, msg.data)
        finally:
            mine.discard(ws)
            await announce(name)
        return ws

    async def handle_static(request: web.Request) -> web.StreamResponse:
        rel = request.path
        if rel in ("", "/"):
            rel = "/index.html"
        elif rel in ("/remote", "/remote/"):
            rel = "/remote.html"

        target = (dist_dir / rel.lstrip("/")).resolve()
        if not target.is_relative_to(dist_dir):
            return web.Response(status=403, text="Forbidden")
        if not target.is_file():
            return web.Response(status=404, text="Not Found")

        ext = target.suffix.lower()
        ctype = EXTRA_MIME.get(ext) or mimetypes.guess_type(str(target))[0] or "application/octet-stream"
        cache_ctl = "no-cache" if ext == ".html" else "public, max-age=3600"
        return web.FileResponse(target, headers={"Content-Type": ctype, "Cache-Control": cache_ctl})

    app.router.add_get("/ws/remote", handle_ws_remote)
    app.router.add_get("/{tail:.*}", handle_static)
    return app


def main() -> None:
    parser = argparse.ArgumentParser(description="MiniDuck 网页仿真台的本机服务")
    parser.add_argument("--host", default="0.0.0.0", help="监听地址（默认 0.0.0.0）")
    parser.add_argument("--port", type=int, default=4173, help="监听端口（默认 4173）")
    parser.add_argument("--dist", type=Path, default=DEFAULT_DIST, help="静态产物目录（默认 web_sim/dist）")
    args = parser.parse_args()

    dist_dir = args.dist.resolve()
    if not (dist_dir / "index.html").is_file():
        raise SystemExit(
            f"找不到仿真台静态文件：{dist_dir / 'index.html'}\n"
            "它随仓库一起下载，请确认仓库完整。"
        )

    display_host = "127.0.0.1" if args.host in ("0.0.0.0", "::") else args.host
    print(
        f"MiniDuck 网页实时仿真台已启动：http://{display_host}:{args.port}/\n"
        f"  - 浏览器打开上述地址即可看到 3D 小鸭子与 5 联示波器\n"
        f"  - 静态目录：{dist_dir}",
        flush=True,
    )
    web.run_app(build_app(dist_dir), host=args.host, port=args.port, print=None)


if __name__ == "__main__":
    main()
