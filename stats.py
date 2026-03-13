"""
LeetCode 训练计划统计脚本
用法: python stats.py
自动扫描 training-plan.md 中的 Result 列，统计并更新底部复盘统计表。
"""

import re
import os
import sys

# 修复 Windows 终端 UTF-8 输出
sys.stdout.reconfigure(encoding="utf-8")

MD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "training-plan.md")

def count_results(content):
    # 匹配表格行中的 Result 列（最后一列）
    # 格式: | 1 | 739 | ... | ✅ ... | 或 | 1 | 739 | ... |  |
    row_pattern = re.compile(
        r"^\|\s*\d+\s*\|"   # | 序号 |
        r"\s*\d+\s*\|"      # | 题号 |
        r"\s*.+?\s*\|"      # | 题目 |
        r"\s*\[Link\].*?\|" # | 链接 |
        r"(.*?)\|",         # | Result |
        re.MULTILINE
    )

    stats = {"✅": 0, "⚠️": 0, "❌": 0, "⏭️": 0, "未做": 0}
    total = 0

    for m in row_pattern.finditer(content):
        total += 1
        result = m.group(1).strip()
        if not result:
            stats["未做"] += 1
        elif result.startswith("✅"):
            stats["✅"] += 1
        elif result.startswith("⚠️"):
            stats["⚠️"] += 1
        elif result.startswith("❌"):
            stats["❌"] += 1
        elif result.startswith("⏭️"):
            stats["⏭️"] += 1
        else:
            # 有内容但不匹配已知标记，算未做
            stats["未做"] += 1

    done = stats["✅"] + stats["⚠️"] + stats["❌"] + stats["⏭️"]
    return total, done, stats


def build_table(total, done, stats):
    def pct(n):
        return f"{n / total * 100:.1f}%" if total else "0%"

    lines = [
        "## 复盘统计",
        "",
        "| 统计项 | 数量 | 占比 |",
        "|--------|------|------|",
        f"| 总题数 | {total} | 100% |",
        f"| 已完成 | {done} | {pct(done)} |",
        f"| ✅ 独立AC | {stats['✅']} | {pct(stats['✅'])} |",
        f"| ⚠️ 看提示后AC | {stats['⚠️']} | {pct(stats['⚠️'])} |",
        f"| ❌ 看了题解 | {stats['❌']} | {pct(stats['❌'])} |",
        f"| ⏭️ 跳过 | {stats['⏭️']} | {pct(stats['⏭️'])} |",
        f"| 🔲 未做 | {stats['未做']} | {pct(stats['未做'])} |",
    ]
    return "\n".join(lines)


def main():
    with open(MD_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    total, done, stats = count_results(content)

    # 替换从 "## 复盘统计" 到下一个表格结束的部分
    new_table = build_table(total, done, stats)
    pattern = re.compile(
        r"## 复盘统计\n.*?\n\|.*统计项.*\n\|[-| ]+\n(?:\|.*\n)*",
        re.DOTALL
    )
    content = pattern.sub(new_table + "\n", content)

    with open(MD_FILE, "w", encoding="utf-8") as f:
        f.write(content)

    # 打印结果到终端
    print("=" * 40)
    print("  LeetCode Hot 100 训练进度统计")
    print("=" * 40)
    print(f"  总题数:       {total}")
    print(f"  已完成:       {done}/{total} ({done/total*100:.1f}%)")
    print("-" * 40)
    print(f"  ✅ 独立AC:    {stats['✅']}")
    print(f"  ⚠️  看提示AC:  {stats['⚠️']}")
    print(f"  ❌ 看了题解:  {stats['❌']}")
    print(f"  ⏭️  跳过:      {stats['⏭️']}")
    print(f"  🔲 未做:      {stats['未做']}")
    print("=" * 40)
    print("✔ 已更新 training-plan.md 底部统计表")


if __name__ == "__main__":
    main()
