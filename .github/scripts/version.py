#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Function: 读取插件版本号 / Print the plugin version
"""打印插件版本号 / Print the plugin version.

唯一来源是插件主类里的 `public const string PluginVersion` 常量：
- BepInEx 元数据取它；
- 程序集版本由 csproj 用同样的正则从该常量推导（GenerateAssemblyInfo=true + <Version>）。

所以发版时只需要改这一处，再打一个同名 tag。本脚本把它和 tag 比对，
避免漏改版本号却照样发出包。

The single source is the PluginVersion constant in the plugin class: BepInEx metadata
reads it, and the csproj derives the assembly version from the same constant.
A release compares it against the tag so a forgotten bump fails the build instead of
shipping a wrong version.
"""

import os
import re
import sys

DEFAULT_SOURCE = os.path.join(
    "COM3D2.Example.Plugin", "COM3D2.Example.Plugin.cs")

# 与 csproj 里 <Version> 用的正则保持一致；允许省略 public，兼容旧 tag
# Keep in sync with the <Version> regex in the csproj; allow omitting `public` for older tags
PATTERN = re.compile(
    r'(?:public\s+)?const\s+string\s+PluginVersion\s*=\s*"([0-9][0-9.]*)"')

# 兼容更早的旧 tag：若源码尚未提取 PluginVersion 常量，则回退读取 [BepInPlugin(..., ..., "x.y.z")]
# Fallback for older tags before PluginVersion was extracted: read [BepInPlugin(..., ..., "x.y.z")]
FALLBACK_PATTERN = re.compile(
    r'\[BepInPlugin\s*\(\s*"[^"]*"\s*,\s*"[^"]*"\s*,\s*"([0-9][0-9.]*)"\s*\)\s*\]',
    re.DOTALL,
)


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SOURCE
    if not os.path.isfile(source):
        sys.exit(f"::error::source not found: {source}")

    with open(source, encoding="utf-8-sig") as f:
        content = f.read()

    match = PATTERN.search(content) or FALLBACK_PATTERN.search(content)
    if not match:
        sys.exit(f"::error::PluginVersion constant not found in {source}")

    print(match.group(1))


if __name__ == "__main__":
    main()
