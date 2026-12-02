"""將參賽原文逐位元組複製到指定的輸出目錄。"""

import os
from pathlib import Path


def main():
    # 以程式所在目錄定位原稿，讓呼叫端可使用任意工作目錄。
    source = Path(__file__).resolve().parent / "line.txt"
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    entry = directory / "entry.txt"
    entry.write_bytes(source.read_bytes())
    # 明確設定權限，即使呼叫端的 umask 較嚴格，評審仍可讀取。
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
