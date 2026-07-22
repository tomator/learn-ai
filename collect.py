import sys, os
from datetime import datetime

def collect(title, note):
    today = datetime.now().strftime("%Y-%m-%d")
    os.makedirs("素材", exist_ok=True)
    path = os.path.join("素材", f"{today}.md")
    # 链接就存超链接，纯文字就存正文
    line = (f"- [{title}]({note})\n" if note.startswith("http")
            else f"- **{title}**：{note}\n")
    with open(path, "a", encoding="utf-8") as f:
        f.write(line)
    print(f"✅ 已收录 → {path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print('用法: python collect.py "标题" "链接或笔记"')
        sys.exit(1)
    collect(sys.argv[1], sys.argv[2])