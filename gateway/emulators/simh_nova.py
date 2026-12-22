# -*- coding: utf-8 -*-
# MIT License
# Copyright (c) 2026 箱庭电子博物馆（Diorama Computer Museum）项目作者
# SPDX-License-Identifier: MIT
"""simh-nova 后端骨架（TASK-201-A）：第二批 SIMH 真跑矩阵第 4 台（Data General Nova）。

结构对齐 `simh_pdp8.py`（母本）：终端文本流；无二进制时
EMULATOR_BINARY_MISSING 并退出；命令文件 + 启动脚本骨架；全部未核实项标
[需核实]，不臆造 SIMH 语法。二进制由用户侧自行编译放入 third_party/ 或设
SIMH_NOVA_BIN（不下载、不编译）。

TASK-376-C（373-P 遗留补齐）：① **注入通道**——Popen 补 `stdin=PIPE`，输入事件
优先直写模拟器 stdin（TTY 文本注入），失败回落命令文件；② **灯条数据** ——
runtime.json 声明的 `indicator_lamps_0`（surface=indicator_lamps，format=mono1）
此前无任何帧产出，本轮补 16 位开关寄存器（SR）单色灯条帧，sink=indicator_lamps。
灯条语义 [需核实]：真机 SR 位图由 SIMH 运行时输出为准，骨架按输入事件记账。

启动方式：python -m gateway.emulators.simh_nova（由网关拉起；不要直接运行）。
自测：python -m gateway.emulators.simh_nova --check-binary（缺失退出码 2，找到退出码 0）
      python -m gateway.emulators.simh_nova --selftest（灯条编码 + stdin 注入，无需 SIMH 二进制）
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any, Optional

from .base import BackendBase

# 就绪横幅 [需核实]：Open SIMH Nova 模拟器横幅字符串以真实发行版输出为准
# （对齐 pdp8 的 "PDP-8 simulator" 模式，此处按同构推断，未实测）
BANNER_RE = "NOVA simulator"

# TASK-376-C：灯条参数（与 runtime.json output_sinks[0] 对齐：16 位 SR、mono1）
LAMP_COUNT = 16
LAMP_FPS = 10.0
LAMP_PERIOD = 1.0 / LAMP_FPS

# 输入 token → TTY 文本 [需核实]：Nova 面板/终端键位映射以发行版手册为准；
# 未列出的 token 不注入文本（仅记账 + 命令文件留痕），不猜键位。
TTY_TEXT_MAP = {
    "KEY_ENTER": "\r", "KEY_RETURN": "\r", "KEY_SPACE": " ",
    "KEY_TAB": "\t", "KEY_ESC": "\x1b", "KEY_BACKSPACE": "\b",
    "KEY_L": "l", "KEY_E": "e", "KEY_D": "d", "KEY_C": "c",
}
for _d in range(10):
    TTY_TEXT_MAP["KEY_%d" % _d] = str(_d)


def _find_binary() -> Optional[str]:
    """SIMH Nova 二进制：环境变量 SIMH_NOVA_BIN 优先，其次 third_party/simh/nova。"""
    env_path = os.environ.get("SIMH_NOVA_BIN")
    if env_path and os.path.isfile(env_path):
        return env_path
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    for name in ("nova", "nova.exe"):
        candidate = os.path.join(root, "third_party", "simh", name)
        if os.path.isfile(candidate):
            return candidate
    return None


def encode_mono1_lamp_frame(sr_value: int, count: int = LAMP_COUNT) -> bytes:
    """TASK-376-C：把开关寄存器值编码为 mono1 灯条位图（MSB 在前，按字节打包）。

    mono1 = 每像素 1 bit，行内从左到右按高位优先打包（16 位 → 2 字节）。
    """
    bits = 0
    for i in range(count):
        if (sr_value >> (count - 1 - i)) & 1:
            bits |= 1 << (count - 1 - i)
    width_bytes = (count + 7) // 8
    return bits.to_bytes(width_bytes, "big", signed=False)


class SimhNovaBackend(BackendBase):
    name = "simh-nova"

    def __init__(self) -> None:
        super().__init__()
        self._proc: Optional[subprocess.Popen] = None
        self._cfg: dict[str, Any] = {}
        self._cmd_path: Optional[str] = None
        self._script_path: Optional[str] = None
        self._banner_seen = False
        # TASK-376-C：灯条/注入状态
        self._sr = 0                      # 16 位开关寄存器（灯条数据源）
        self._lamp_id = 0
        self._lamp_stop = threading.Event()
        self._lamp_thread: Optional[threading.Thread] = None
        self._inject_ok = 0
        self._inject_fallback = 0

    # ---------------------------------------------------------------- start
    def on_start(self, msg: dict[str, Any]) -> None:
        cfg = msg.get("config") or {}
        self._cfg = cfg
        machine = cfg.get("machine", "nova")   # 本后端只服务 nova；machine 仅记录
        media = cfg.get("media") or []            # 用户自备介质；红线：不自动下载
        binary = _find_binary()
        if binary is None:
            self.emit_error(
                "EMULATOR_BINARY_MISSING",
                "SIMH Nova 二进制未找到：请放入 third_party/simh/nova 或设置环境变量 "
                "SIMH_NOVA_BIN（见 licenses/SIMH.md）")
            self.emit_state("stopped", reason="binary_missing")
            self.log("start 拒绝：binary_missing（machine=%s）" % machine)
            raise SystemExit(1)

        self._cmd_path = os.path.join(tempfile.gettempdir(), "diorama_nova_cmds.txt")
        self._script_path = os.path.join(tempfile.gettempdir(), "diorama_nova_start.ini")
        self._write_script(machine, media)
        # 拉起方式 [需核实]：与 pdp8 同构（SIMH 惯例支持命令行给启动脚本文件）
        cmd = [binary, self._script_path]
        self.log("Popen: %s" % " ".join(cmd))
        # TASK-376-C：补 stdin=PIPE —— 注入通道落地（此前仅命令文件，模拟器不读）
        self._proc = subprocess.Popen(
            cmd, cwd=os.path.dirname(binary),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, bufsize=1, encoding="utf-8", errors="replace")
        self.emit_state("starting")
        for stream_name, stream in (("stderr", self._proc.stderr),
                                    ("stdout", self._proc.stdout)):
            t = threading.Thread(target=self._pump, args=(stream_name, stream),
                                 daemon=True)
            t.start()
        self._start_lamps()

    # ---------------------------------------------------------------- 灯条（TASK-376-C）
    def _start_lamps(self) -> None:
        """启动灯条发射线程：mono1 帧，sink=indicator_lamps，10 fps。"""
        if self._lamp_thread and self._lamp_thread.is_alive():
            return
        self._lamp_stop.clear()
        self._lamp_thread = threading.Thread(target=self._lamp_loop, daemon=True)
        self._lamp_thread.start()
        self.log("灯条线程启动：%d 位 mono1 / %.1f fps（surface=indicator_lamps）"
                 % (LAMP_COUNT, LAMP_FPS))

    def _lamp_loop(self) -> None:
        while not self._lamp_stop.wait(LAMP_PERIOD):
            self._emit_lamp_frame()

    def _emit_lamp_frame(self) -> None:
        payload = encode_mono1_lamp_frame(self._sr)
        self._lamp_id += 1
        self.emit({
            "type": "frame",
            "frame_id": self._lamp_id,
            "width": LAMP_COUNT,
            "height": 1,
            "format": "mono1",
            "codec": "raw",
            "sink": "indicator_lamps",
            "data_b64": base64.b64encode(payload).decode("ascii"),
            "ts": time.time(),
        })

    def _set_sr_bit(self, key: str, value: Any) -> None:
        """按输入事件记账 SR（灯条数据源）。位号取 KEY_<d> 的数字；其余键仅置最高位提示。"""
        token = str(key or "")
        digit = token[4:] if token.startswith("KEY_") else ""
        if digit.isdigit() and 0 <= int(digit) < LAMP_COUNT:
            bit = int(digit)
            if value:
                self._sr |= (1 << bit)
            else:
                self._sr &= ~(1 << bit)
        elif value:
            self._sr ^= 0x8000      # 非数字键：最高位翻转作可见反馈（[需核实]）
        self._emit_lamp_frame()

    def _write_script(self, machine: str, media: list[str]) -> None:
        """启动脚本骨架（[需核实] 命令名与语法；不伪装成可运行成品）。"""
        lines = [
            "; diorama nova 启动脚本（TASK-201-A 骨架，命令逐条 [需核实]）",
            "; machine=%s" % machine,
        ]
        for m in media:
            lines.append("; media（用户自备，红线仅引用）: %s" % m)
        lines.append("; [需核实] Nova 交互命令（BOOT/CONT/EXIT 等）以发行版手册为准")
        with open(self._script_path or "", "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")

    def _pump(self, stream_name: str, stream: Any) -> None:
        for raw in stream:
            self._parse_simh_line(stream_name, raw.rstrip("\n"))

    def _parse_simh_line(self, stream_name: str, line: str) -> None:
        """终端文本流转接：只记录文本、判定就绪；**主画面不产帧**（灯条另见 _lamp_loop）。"""
        if not line.strip():
            return
        if not self._banner_seen and BANNER_RE in line:
            self._banner_seen = True
            self.emit_state("running")
            self.log("识别启动横幅→running（流=%s，[需核实]横幅格式）" % stream_name)
        self.log("TTY[%s] %s" % (stream_name, line[:200]))

    # ---------------------------------------------------------------- 输入（TTY 文本注入）
    def on_input(self, msg: dict[str, Any]) -> None:
        key = msg.get("key")
        mp = msg.get("map", "keyboard")
        value = msg.get("value")
        self.emit({"type": "input_ack", "map": mp, "key": key, "value": value})
        # TASK-376-C：优先直写模拟器 stdin（真注入）；无进程/写失败回落命令文件
        text = TTY_TEXT_MAP.get(str(key)) if value else None
        ok = bool(text) and self._inject_text(text)
        self._set_sr_bit(str(key), value)
        self._write_cmd({"cmd": "input", "as": "tty_text", "map": mp,
                         "key": key, "value": bool(value),
                         "injected": "stdin" if ok else "cmdfile"})
        if ok:
            self._inject_ok += 1
        else:
            self._inject_fallback += 1
            self.log("注入回落命令文件（key=%s；文本映射[需核实]）" % key)

    def _inject_text(self, text: str) -> bool:
        """TASK-376-C：把文本写入模拟器 stdin；返回是否写入成功。"""
        proc = self._proc
        if not proc or proc.poll() is not None or proc.stdin is None:
            return False
        try:
            proc.stdin.write(text)
            proc.stdin.flush()
            return True
        except (OSError, ValueError) as exc:
            self.log("stdin 注入失败：%s" % exc)
            return False

    # ---------------------------------------------------------------- 快照（骨架）
    def on_save_state(self, msg: dict[str, Any]) -> None:
        sid = str(msg.get("id", "s"))
        self._write_cmd({"cmd": "save", "id": sid, "ts": time.time(),
                         "sr": self._sr})
        self.log("save 命令已写入命令文件（id=%s；SIMH 命令名 [需核实]）" % sid)

    def on_load_state(self, msg: dict[str, Any]) -> None:
        sid = str(msg.get("id", "s"))
        self._write_cmd({"cmd": "load", "id": sid, "ts": time.time()})
        self.log("load 命令已写入命令文件（id=%s；SIMH 命令名 [需核实]）" % sid)

    # ---------------------------------------------------------------- 下发通道
    def _write_cmd(self, obj: dict[str, Any]) -> bool:
        """命令文件留痕（注入回落的第二通道 / 快照记账）。"""
        if not self._cmd_path:
            self.log("命令下发跳过：未初始化通道")
            return False
        try:
            with open(self._cmd_path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(obj, ensure_ascii=False) + "\n")
            return True
        except OSError as exc:
            self.log("命令写入失败: %s" % exc)
            return False

    # ---------------------------------------------------------------- stop
    def on_stop(self, msg: dict[str, Any]) -> None:
        self._lamp_stop.set()
        self._write_cmd({"cmd": "stop", "ts": time.time()})
        if self._proc and self._proc.poll() is None:
            try:
                self._proc.terminate()
                self._proc.wait(timeout=3)
            except (OSError, subprocess.TimeoutExpired):
                self._proc.kill()
        self.emit_state("stopped", reason="user")


def selftest() -> int:
    """TASK-376-C：灯条编码 + stdin 注入自测（不依赖 SIMH 二进制，零下载）。"""
    ok = True
    # 灯条编码：0x0001 → 只有最低位亮（MSB 打包 → 后 8 位为 1）
    f0 = encode_mono1_lamp_frame(0)
    f1 = encode_mono1_lamp_frame(0x0001)
    f8000 = encode_mono1_lamp_frame(0x8000)
    print("lamp mono1 bytes=%d：sr=0x0000 %s / sr=0x0001 %s / sr=0x8000 %s"
          % (len(f0), f0.hex(), f1.hex(), f8000.hex()))
    ok &= (len(f0) == 2 and f0 == b"\x00\x00" and f1 == b"\x00\x01"
           and f8000 == b"\x80\x00")
    # stdin 注入：用 python 子进程替代 SIMH（只验证通道，不涉及模拟器）
    backend = SimhNovaBackend()
    backend._proc = subprocess.Popen(
        [sys.executable, "-c", "import sys;print(sys.stdin.readline().strip())"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
        encoding="utf-8", errors="replace")
    injected = backend._inject_text("PROBE\n")
    backend._proc.stdin.close()
    echoed = backend._proc.stdout.readline().strip()
    backend._proc.wait(timeout=10)
    print("stdin 注入：写=%s 回读=%r rc=%s" % (injected, echoed, backend._proc.returncode))
    ok &= bool(injected) and echoed == "PROBE" and backend._proc.returncode == 0
    # 无进程时回落路径必须返回 False（不得抛异常）
    backend._proc = None
    fallback = backend._inject_text("X")
    print("无进程回落：_inject_text → %s（期望 False）" % fallback)
    ok &= fallback is False
    print("SELFTEST %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="simh-nova 后端（TASK-201-A 骨架）")
    parser.add_argument("--check-binary", action="store_true",
                        help="检查 SIMH Nova 二进制；缺失退出码 2，找到退出码 0")
    parser.add_argument("--selftest", action="store_true",
                        help="灯条 mono1 编码 + stdin 注入自测（无需 SIMH 二进制）")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.check_binary:
        path = _find_binary()
        if path:
            print("SIMH Nova 二进制: %s" % path)
            return 0
        print("SIMH Nova 二进制缺失（third_party/simh/nova 或环境变量 SIMH_NOVA_BIN）")
        return 2
    SimhNovaBackend().run()
    return 0


if __name__ == "__main__":
    sys.exit(main())