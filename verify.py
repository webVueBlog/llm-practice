"""Run offline checks on copies, then append a public, reproducible record."""
import json
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "checks.js"
PREFIX = "window.checks = "
records = json.loads(LOG.read_text(encoding="utf-8").removeprefix(PREFIX)) if LOG.exists() else []
rooms = json.loads((ROOT / "rooms.json").read_text(encoding="utf-8-sig"))
page = (ROOT / "index.html").read_text(encoding="utf-8")
results = []


def record(topic, title, how, expected, actual, lesson):
    results.append(dict(date=date.today().isoformat(), topic=topic, title=title,
                        how=how, expected=expected, actual=actual,
                        ok=expected == actual, lesson=lesson))


def run_example(items):
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "copy.json"
        source.write_text(json.dumps(items), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "demo.py"), str(source)],
                              capture_output=True, encoding="utf-8", timeout=10)
        if proc.returncode:
            return "脚本运行失败，请在本地检查输入"
        return " / ".join(proc.stdout.splitlines())


first = run_example(rooms)
last = run_example(rooms[-1:] + rooms[:-1])
summary = "跳过重复键 room:001 / 读入 3 条，存入 2 条，跳过 1 条 / room:001 "
record("数据校验", "重复编号时，实际保存了哪个名字？",
       "按原顺序复制 rooms.json，运行 demo.py，核对跳过的键、统计和两个房型。",
       summary + "豪华大床房 / room:002 标准双床房", first,
       "只看条数会漏掉保留错误记录的问题。验收时把编号和查回的名字一起写进预期。")
record("反例验证", "统计没变，查回的名字会变吗？",
       "把最后一条移到副本最前面，再运行同一个脚本。只改变顺序，比较两个结果。",
       summary + "景观大床房 / room:002 标准双床房", last,
       "如果业务要求保留最新记录，就要明确时间依据。仅按输入顺序保留第一条，顺序变了，结果也会变。")
templates = (ROOT / "提问模板.md").read_text(encoding="utf-8-sig").split("\n## ")[1:]
links = re.findall(r'<a download href="([^"]+)"', page)
matches = sum(part.split("\n", 1)[1].strip() in page for part in templates)
valid = {name for name in links if (ROOT / name).is_file()}
record("页面校验", "模板原文和练习文件是否齐全？",
       "比对提问模板.md 的正文，检查四个下载目标的文件名和本地文件。",
       "3/3 个模板一致，4 个文件匹配",
       f"{matches}/{len(templates)} 个模板一致，{len(valid & {'rooms.json','demo.py','提问模板.md','01-从需求到批处理.md'})} 个文件匹配",
       "本地文件存在只说明资料已备齐。上线后还要实际下载，并比较内容，避免链接指向错误版本。")
for item in results:
    print("通过" if item["ok"] else "未通过", item["title"])
# Preserve distinct runs, without duplicating identical results on repeated checks.
previous = [r for r in records if r["title"] in {item["title"] for item in results}]
if previous[:len(results)] != results:
    LOG.write_text(PREFIX + json.dumps(results + records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
sys.exit(0 if all(r["ok"] for r in results) else 1)
