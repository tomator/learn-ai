learn-ai
星星的 AI 学习工程（Phase 0 · 开发回温）。目标是用项目驱动的方式找回编程手感，并为「国际前沿知识自媒体」攒一套内容管理工具。

环境
Python 3.13（安装时务必勾选 Add to PATH）
依赖见 requirements.txt：pip install -r requirements.txt
推荐用 Cursor 当 AI 副驾（Ctrl+K 改代码 / Ctrl+L 问答）
进度
✅ Day 1–19 完成：变量 / 流程控制 / 数据结构 / 函数 / OOP / 异常处理 / 文件读写 / Git
⏭ Day 20 起：每日素材收集器 → 收尾与公开承诺
文件说明
文件	用途
helloworld.py	Day1 入门，input 循环打招呼
testfor.py	Day4 流程控制，1–100 求和
day5.py	Day5 用 dict 统计词频
day6.py	Day6 函数与 lambda
models.py	Day13/14 Article 类（OOP）
day13.py	跨文件 import Article 示例
day16.py	Day16 异常处理
day17.py	文件批量整理：按「扩展名 / 修改日期」归档到子目录
day19.py	批量给文件加当天日期前缀重命名
todo.py	学习记录器：把每天学到的新东西存进 learned.json（JSON 持久化、set 去重）
learned.json	学习记录数据
怎么跑
# 基础练习
python day5.py
python day16.py

# 文件批量整理（参数可选，默认 ./Documents/demo）
python day17.py [目录路径]

# 批量加当天日期前缀（参数可选，默认 ./Documents/demo）
python day19.py [目录路径]

# 学习记录器（交互式，输入 over 或回车退出）
python todo.py
提示：day17.py / day19.py 现在路径可参数化，直接 python day17.py /path/to/folder 即可处理任意目录，不再写死 ./Documents/demo。

下一步
Day 20：做每日素材收集器 collect.py，把工具串成自媒体内容基建
Day 21：全量 push GitHub + 各项目补 README + 发 200 字学习小结