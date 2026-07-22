import os, sys
from datetime import datetime

def add_date_prefix(folder="./Documents/demo"):
    """给 demo 文件夹下的文件批量加上今天日期前缀，如 2026-07-21_xxx.pdf"""
    today = datetime.now().strftime("%Y-%m-%d")
    for f in os.listdir(folder):
        src = os.path.join(folder, f)
        if not os.path.isfile(src):
            print(f"跳过文件夹: {f}")
            continue
        # 已有今天日期前缀则跳过
        if f.startswith(today + "_"):
            print(f"已跳过（已有前缀）: {f}")
            continue
        new_name = f"{today}_{f}"
        dest = os.path.join(folder, new_name)
        os.rename(src, dest)
        print(f"已重命名: {f} -> {new_name}")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "./Documents/demo"
    add_date_prefix(target)
