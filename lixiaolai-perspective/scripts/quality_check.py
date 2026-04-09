#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path


def check(name: str, ok: bool) -> str:
    return f"{name}: {'PASS' if ok else 'FAIL'}"


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: quality_check.py <SKILL.md>")
        return 1

    path = Path(sys.argv[1]).expanduser().resolve()
    text = path.read_text()

    model_count = text.count("### 模型")
    heuristic_count = sum(
        1
        for line in text.splitlines()
        if re.match(r"^\d+\.\s+\*\*", line.strip())
    )

    boundary_section = ""
    if "## 诚实边界" in text:
        boundary_section = text.split("## 诚实边界", 1)[1].split("## ", 1)[0]
    boundary_count = sum(1 for line in boundary_section.splitlines() if line.strip().startswith("- "))

    checks = [
        check("心智模型数量在 3-7 之间", 3 <= model_count <= 7),
        check("决策启发式数量在 5-10 之间", 5 <= heuristic_count <= 10),
        check("包含人物版身份卡", "## 身份卡" in text),
        check("包含回答工作流", "## 回答工作流（Agentic Protocol）" in text),
        check("包含表达DNA", "## 表达DNA" in text or "## 表达 DNA" in text),
        check("诚实边界至少 3 条", boundary_count >= 3),
        check("包含调研来源", "## 附录：调研来源" in text),
        check("不是转述版", "如果按李笑来的思路" not in text and "知非" not in text),
    ]

    print("\n".join(checks))
    return 0 if all(line.endswith("PASS") for line in checks) else 2


if __name__ == "__main__":
    raise SystemExit(main())
