#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把一批壁纸成品组装成可交付的压缩包（含使用说明.txt）。

用法:
    python make_delivery_pack.py --src <成品目录> --theme <主题名> --out <输出目录>

约定:
    <成品目录>/壁纸成品/     存放 5 个尺寸的壁纸（文件名含 手机/平板/电脑/内屏/外屏）
    <成品目录>/设备样机图/   可选，会一并放进交付包
输出:
    <输出目录>/交付包/           整理重命名后的文件 + 使用说明.txt
    <输出目录>/<主题>_全设备套装.zip
"""

import argparse
import shutil
import sys
import zipfile
from pathlib import Path

DEVICE_MAP = [
    ("外屏", "折叠屏外屏", "3x7"),
    ("内屏", "折叠屏内屏", "1x1"),
    ("手机", "手机", "9x16"),
    ("平板", "平板", "3x4"),
    ("电脑", "电脑", "16x9"),
]

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp"}

READ_ME = """{theme} · 全设备壁纸套装
====================================

共 {count} 张原图，JPG 格式，对应关系如下：

{file_list}

【怎么设置】
· iPhone：相册打开图片 → 分享 → 用作墙纸 → 关闭"视角缩放"更清晰
· 安卓：相册 → 更多/设置 → 设为壁纸；部分机型可在"壁纸与个性化"里直接选图片
· 平板 / 电脑：把图片拷到设备，设为桌面背景；电脑建议选"填充"或"适应"
· 折叠屏：内屏用 1:1 那张，外屏用 3:7 那张，别用手机版硬套

【注意事项】
1. 原创设计，仅供个人自用，请勿二次售卖、转售或商用。
2. 虚拟商品，文件发出后不支持退款，介意勿拍。
3. 图片请勿二次压缩转发，压缩后会掉画质。

有任何下载或设置问题，随时私信我。
"""


def classify(path: Path):
    for key, label, ratio in DEVICE_MAP:
        if key in path.name:
            return label, ratio
    return None, None


def collect(src: Path):
    wallpaper_dir = src / "壁纸成品"
    base = wallpaper_dir if wallpaper_dir.is_dir() else src
    files = [p for p in base.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXT]
    named, unknown = [], []
    for p in sorted(files):
        label, ratio = classify(p)
        if label:
            named.append((label, ratio, p))
        else:
            unknown.append(p)
    mockups = []
    md = src / "设备样机图"
    if md.is_dir():
        mockups = [p for p in sorted(md.iterdir()) if p.is_file() and p.suffix.lower() in IMG_EXT]
    return named, mockups, unknown


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, nargs="+", help="一个或多个成品目录；多个时用各自目录名当前缀")
    ap.add_argument("--theme", required=True, help="套装名，也用作 zip 文件名")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    srcs = [Path(s).expanduser().resolve() for s in args.src]
    out = Path(args.out).expanduser().resolve()
    for s in srcs:
        if not s.is_dir():
            sys.exit(f"源目录不存在: {s}")

    multi = len(srcs) > 1
    pkg = out / "交付包"
    if pkg.exists():
        shutil.rmtree(pkg)
    pkg.mkdir(parents=True)

    lines, total, mockup_seen = [], 0, set()
    for src in srcs:
        named, mockups, unknown = collect(src)
        if not named:
            sys.exit(f"没识别到任何壁纸: {src}（文件名需含 手机/平板/电脑/内屏/外屏）")
        for p in unknown:
            print(f"[提示] 跳过未识别文件: {p.name}")

        tag = args.theme if not multi else src.name.strip("_ ")
        for label, ratio, p in named:
            target = pkg / f"{tag}_{label}_{ratio}{p.suffix.lower()}"
            shutil.copy2(p, target)
            total += 1
            prefix = f"{tag} · " if multi else ""
            lines.append(f"· {prefix}{label}（{ratio.replace('x', ':')}）→ {target.name}")

        for p in mockups:
            if p.name in mockup_seen:
                continue
            mockup_seen.add(p.name)
            shutil.copy2(p, pkg / f"预览_{p.name}")

    (pkg / "使用说明.txt").write_text(
        READ_ME.format(theme=args.theme, count=total, file_list="\n".join(lines)),
        encoding="utf-8",
    )

    zip_path = out / f"{args.theme}_全设备套装.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(pkg.iterdir()):
            zf.write(f, f.name)

    size_mb = zip_path.stat().st_size / 1024 / 1024
    print(f"壁纸 {total} 张，样机 {len(mockup_seen)} 张，主题目录 {len(srcs)} 个")
    for line in lines:
        print("  " + line)
    print(f"交付包: {pkg}")
    print(f"压缩包: {zip_path}  ({size_mb:.2f} MB)")
    ratios = {ratio for src in srcs for _, ratio, _ in collect(src)[0]}
    missing = {"9x16", "3x4", "16x9", "1x1", "3x7"} - ratios
    if missing:
        print(f"[警告] 缺少比例: {', '.join(sorted(missing))} —— 全设备套装不完整")
    else:
        print("✅ 5 个比例齐全")
    if size_mb > 100:
        print("[警告] 超过 100MB，买家下载体验差，建议压到 80MB 以内")


if __name__ == "__main__":
    main()
