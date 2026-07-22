import os, shutil
from datetime import datetime

folder = "./Documents/demo"

for f in os.listdir(folder):
    src = os.path.join(folder, f)
    # 跳过已有文件夹
    if os.path.isdir(src):
        print(f"跳过已有文件夹: {f}")
        continue
    if os.path.isfile(src):
        ext_name = f.split(".")[-1].lower() if "." in f else "unknown"
        # 按文件修改日期建子目录
        date_str = datetime.fromtimestamp(os.path.getmtime(src)).strftime("%Y-%m-%d")
        dest_dir = os.path.join(folder, ext_name, date_str)
        print(f"目标目录: {dest_dir}")
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, f)
        shutil.move(src, dest)
        print(f"已移动: {src} -> {dest}")