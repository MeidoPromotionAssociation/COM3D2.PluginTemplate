#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Function: 组装单个目标（COM3D2 / COM3D25）的发布 zip / Assemble the release zip for one target
"""组装发布 zip / Assemble the release zip.

解压到游戏根目录后，目录布局与 BepInEx 插件加载路径一致：

    BepInEx/plugins/<PluginDir>/<Plugin>.dll (+ 依赖 DLL / dependency DLLs)
    BepInEx/plugins/<PluginDir>/README.md
    BepInEx/plugins/<PluginDir>/LICENSE
    README.md

如果你的插件还需要携带本地文档、配置模板或额外资源目录，可以参考下方 `add_tree` 的用法
扩展打包内容。

The zip mirrors the layout BepInEx expects after extracting into the game root.
If your plugin ships extra docs, assets, or config templates, extend this script using
`add_tree` below.
"""

import argparse
import os
import sys
import time
import zipfile

# 目标定义 / Target definitions
TARGETS = {
    "COM3D2": {
        "plugin_dir": "COM3D2.Example.Plugin",
        "plugin_dll": "COM3D2.Example.Plugin.dll",
        "build_dir": os.path.join("COM3D2", "net35"),
        "zip_name": "COM3D2.Example.Plugin",
    },
    "COM3D25": {
        "plugin_dir": "COM3D25.Example.Plugin",
        "plugin_dll": "COM3D25.Example.Plugin.dll",
        "build_dir": os.path.join("COM3D25", "net48"),
        "zip_name": "COM3D25.Example.Plugin",
    },
}


def zip_date_time(path=None):
    """zip 条目时间戳：文件用自己的修改时间，目录用打包时刻。
    Timestamp for a zip entry: a file keeps its own modification time, a directory gets
    the packaging time."""
    stamp = os.path.getmtime(path) if path else time.time()
    local = time.localtime(stamp)
    # zip 的时间字段最早只能表示 1980 年 / the zip timestamp cannot represent years before 1980
    if local.tm_year < 1980:
        return (1980, 1, 1, 0, 0, 0)
    return local[:6]


def add_dir(zf, name):
    info = zipfile.ZipInfo(name.rstrip("/") + "/", date_time=zip_date_time())
    info.external_attr = (0o40755 << 16) | 0x10
    info.compress_type = zipfile.ZIP_STORED
    zf.writestr(info, b"")


def add_file(zf, src, arcname):
    info = zipfile.ZipInfo(arcname, date_time=zip_date_time(src))
    info.external_attr = 0o100644 << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    with open(src, "rb") as f:
        zf.writestr(info, f.read(), compresslevel=9)


def add_tree(zf, src_dir, arc_prefix, skip=()):
    """递归加入目录，按名称排序以保证输出稳定 / Recursively add a directory, sorted for stable output."""
    added = 0
    for root, dirs, files in os.walk(src_dir):
        dirs.sort()
        rel_root = os.path.relpath(root, src_dir).replace(os.sep, "/")
        rel_root = "" if rel_root == "." else rel_root + "/"
        add_dir(zf, arc_prefix + "/" + rel_root)
        for name in sorted(files):
            if name in skip:
                continue
            add_file(zf, os.path.join(root, name), arc_prefix + "/" + rel_root + name)
            added += 1
    return added


def main():
    parser = argparse.ArgumentParser(description="Assemble a release zip")
    parser.add_argument("--target", required=True, choices=sorted(TARGETS))
    parser.add_argument("--version", required=True, help="例如 0.0.1 / e.g. 0.0.1")
    parser.add_argument("--build-root", required=True,
                        help="dotnet build 的输出根目录（bin/Release）/ dotnet build output root")
    parser.add_argument("--repo-root", default=".", help="仓库根目录 / repository root")
    parser.add_argument("--output-dir", default="dist", help="zip 输出目录 / output directory")
    args = parser.parse_args()

    target = TARGETS[args.target]
    repo_root = os.path.abspath(args.repo_root)
    build_dir = os.path.join(os.path.abspath(args.build_root), target["build_dir"])
    plugin_dir = target["plugin_dir"]

    if not os.path.isdir(build_dir):
        sys.exit(f"::error::build output not found: {build_dir}")

    dlls = sorted(n for n in os.listdir(build_dir) if n.lower().endswith(".dll"))
    if not dlls:
        sys.exit(f"::error::no dll found in {build_dir}")
    expected_plugin_dll = target["plugin_dll"]
    if expected_plugin_dll not in dlls:
        sys.exit(f"::error::{expected_plugin_dll} not found in {build_dir}, got {dlls}")

    readme_md = os.path.join(repo_root, "README.md")
    if not os.path.isfile(readme_md):
        sys.exit(f"::error::missing file: {readme_md}")

    license_file = os.path.join(repo_root, "LICENSE")

    os.makedirs(os.path.join(repo_root, args.output_dir), exist_ok=True)
    zip_path = os.path.join(
        repo_root, args.output_dir, f"{target['zip_name']}-{args.version}.zip")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        # 目录条目 / directory entries
        add_dir(zf, "BepInEx")
        add_dir(zf, "BepInEx/plugins")
        add_dir(zf, f"BepInEx/plugins/{plugin_dir}")

        # 插件本体与依赖 / plugin and its dependencies
        for name in dlls:
            add_file(zf, os.path.join(build_dir, name),
                     f"BepInEx/plugins/{plugin_dir}/{name}")

        # 文档与许可证 / documentation and license
        add_file(zf, readme_md, f"BepInEx/plugins/{plugin_dir}/README.md")
        if os.path.isfile(license_file):
            add_file(zf, license_file, f"BepInEx/plugins/{plugin_dir}/LICENSE")

        # 顶层再放一份 README，方便解压前阅读 / one more copy of README at the archive root
        add_file(zf, readme_md, "README.md")

        # 如需打包额外的本地文档或资源目录，可取消注释并调整路径：
        # To bundle extra local docs or asset folders, uncomment and adjust paths:
        # docs_src = os.path.join(repo_root, "Document")
        # if os.path.isdir(docs_src):
        #     add_tree(zf, docs_src, f"BepInEx/plugins/{plugin_dir}/Document")

    # 自检：不允许出现 pdb 调试符号文件
    # Sanity check: no pdb debug symbols in the release archive
    with zipfile.ZipFile(zip_path) as zf:
        names = zf.namelist()
    bad = [n for n in names if n.lower().endswith(".pdb")]
    if bad:
        sys.exit(f"::error::unexpected entries in {zip_path}: {bad}")

    size = os.path.getsize(zip_path)
    print(f"built {zip_path} ({len(names)} entries, {size} bytes)")
    print("  plugin dlls: " + ", ".join(dlls))


if __name__ == "__main__":
    main()
