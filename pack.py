#!/usr/bin/env python3
"""打包项目为 zip 文件，排除不需要的文件和目录"""

import os
import zipfile

# 项目根目录
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_NAME = os.path.basename(PROJECT_DIR)

# 输出目录
OUTPUT_DIR = os.path.join(os.path.dirname(PROJECT_DIR), "交付产物")
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_ZIP = os.path.join(OUTPUT_DIR, f"{PROJECT_NAME}.zip")

# 需要排除的目录
EXCLUDE_DIRS = {
    "node_modules",
    "venv",
    ".venv",
    ".git",
    ".playwright-mcp",
    "docs",
    ".omc",
    ".windsurf",
    ".agent",
    "build",
    "dist",
    "target",
    ".idea",
    ".vscode",
    "__pycache__",
}

# 需要排除的文件
EXCLUDE_FILES = {
    "轨迹.md",
    "项目轨迹.md",
    "CLAUDE.md",
    "result.md",
    "rule.md",
    "nul",
    "pack.py",
    ".DS_Store",
    "Thumbs.db",
}

# 需要排除的扩展名
EXCLUDE_EXTENSIONS = {
    ".log",
    ".pyc",
    ".pyo",
}


def should_exclude(rel_path):
    """判断文件/目录是否应被排除"""
    parts = rel_path.replace("\\", "/").split("/")

    # 检查路径中是否包含排除目录
    for part in parts:
        if part in EXCLUDE_DIRS:
            return True

    # 检查文件名
    filename = parts[-1]
    if filename in EXCLUDE_FILES:
        return True

    # 检查扩展名
    _, ext = os.path.splitext(filename)
    if ext.lower() in EXCLUDE_EXTENSIONS:
        return True

    # 排除隐藏文件/目录（以.开头），但保留 .gitignore 和 .dockerignore
    for part in parts:
        if part.startswith(".") and part not in {".gitignore", ".dockerignore"}:
            return True

    return False


def main():
    file_count = 0
    with zipfile.ZipFile(OUTPUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(PROJECT_DIR):
            # 过滤目录（原地修改以阻止 os.walk 进入）
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not (d.startswith(".") and d not in {".gitignore", ".dockerignore"})]

            for filename in files:
                filepath = os.path.join(root, filename)
                rel_path = os.path.relpath(filepath, PROJECT_DIR)

                if should_exclude(rel_path):
                    continue

                arcname = os.path.join(PROJECT_NAME, rel_path)
                zf.write(filepath, arcname)
                file_count += 1

    zip_size = os.path.getsize(OUTPUT_ZIP)
    size_mb = zip_size / (1024 * 1024)
    print(f"打包完成: {OUTPUT_ZIP}")
    print(f"文件数量: {file_count}")
    print(f"包体积: {size_mb:.2f} MB")


if __name__ == "__main__":
    main()
