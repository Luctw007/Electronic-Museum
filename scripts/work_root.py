# -*- coding: utf-8 -*-
# MIT License
# Copyright (c) 2026 箱庭电子博物馆（Diorama Computer Museum）项目作者
# SPDX-License-Identifier: MIT
"""work 根解析（跨线路径的单一事实源，TASK-96B/226-B 收束）。

解析优先级：
1. 环境变量 DCM_WORK：显式指定（如 VM 把共享盘挂成任意盘符/UNC 路径时）；
2. 自动探测：monorepo 根（本文件上三级）再上溯两级得 <…>（即 <…>/01/repo 的
   祖父目录），若"长得像" work 根（同时含 06/07/08 线目录之一与 00_*.md 交接
   文档）则认定；
3. 都不可得返回 None——调用方一律回退 monorepo 镜像（GitHub 克隆开箱即用，
   work 根不是必须存在的）。

约定：本模块不含任何绝对路径字面量；跨线路径一律由调用方
os.path.join(WORK_ROOT, …) 拼接，且使用前必须做 isdir/isfile 存在性检查。
"""

import os

MONOREPO_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))


def _looks_like_work_root(path: str) -> bool:
    """父目录同时含 06/07/08 之一与 00_*.md 交接文档，才认定为 work 根。"""
    if not path or not os.path.isdir(path):
        return False
    try:
        names = os.listdir(path)
    except OSError:
        return False
    line_dirs = {"06", "07", "08"} & set(names)
    docs = any(n.startswith("00_") and n.endswith(".md") for n in names)
    return bool(line_dirs and docs)


def resolve_work_root():
    """返回 work 根绝对路径；探测不到返回 None（调用方走 monorepo 镜像）。"""
    env = os.environ.get("DCM_WORK")
    if env and os.path.isdir(env):
        return env
    parent = os.path.dirname(os.path.dirname(MONOREPO_ROOT))
    if _looks_like_work_root(parent):
        return parent
    return None
