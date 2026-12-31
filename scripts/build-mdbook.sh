#!/usr/bin/env bash
# Build the Traditional Chinese reading edition. --serve previews the built output.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"
command -v mdbook >/dev/null || { echo "Install mdBook 0.4.52. See scripts/README.md for setup." >&2; exit 1; }

PYTHON_BIN=python
if ! command -v "$PYTHON_BIN" >/dev/null; then
  PYTHON_BIN=python3
fi
command -v "$PYTHON_BIN" >/dev/null || { echo "Install Python 3.10 or later" >&2; exit 1; }

SRC_DIR="book/src"
mkdir -p "$SRC_DIR"
cat > "$SRC_DIR/SUMMARY.md" <<'EOF'
# Summary

[書本版導讀](README.md)

# 共用基礎

- [Stage 0 — 認識 AI 代理人](stages/00-foundations.md)
- [Stage 1 — 認識語言模型](stages/01-llm-basics.md)
- [Stage 2 — 提示詞設計](stages/02-prompt-engineering.md)
- [Stage 3 — 工具、連接、技能與記憶](stages/tools-and-skills.md)

# 路線 A — 用 Personal Agent

- [路線 A 怎麼走](branches/for-everyday-users.md)
- [A1 — 整理訊息](tracks/personal/A1-read-messages.md)
- [A2 — 看行事曆](tracks/personal/A2-check-calendar.md)
- [A3 — 存成 Skill](tracks/personal/A3-save-the-method.md)
- [A4 — 時間到就做](tracks/personal/A4-every-sunday.md)
- [各家個人助手的設定（查閱）](resources/personal-assistant-reference.md)

# 路線 B — 用 Coding Agent

- [B1 — 想清楚](tracks/cli/A1-cli-intro.md)
- [B2 — 守規則](tracks/cli/A2-cli-workflow.md)
- [B3 — 接工具](stages/05-claude-code-ecosystem.md)
- [B4 — 串流程](tracks/cli/code-and-test.md)
- [B、C 共用 — 邊界、Harness 與 Loop](stages/harness-and-loop.md)
- [B、C 共用 — 挑錯與精簡規則](stages/review-and-trim.md)
- [B5 — 做完成](tracks/cli/A3-cli-production.md)
- [各家助手的功能（查閱）](resources/coding-agent-reference.md)
- [用 GitHub 一起改（選做）](tracks/cli/github-lab.md)

# 路線 C — 自己做 Agent

- [C1 — 工具與迴圈](stages/03-tool-use-and-hello-agent.md)
- [C2 — 查資料、記偏好](stages/06-memory-rag.md)
- [C3 — 排流程](stages/04-agent-frameworks.md)
- [C4 — 上線](stages/07-multi-agent-production.md)
- [框架、分工與上線檢查（查閱）](resources/agent-build-reference.md)

# 選修與專題

- [選修 — 操作網頁](stages/08-agent-interfaces.md)
- [B、C 選修 — 進階設計](stages/07.5-advanced-agentic-concepts.md)
- [結業專題](CAPSTONE.md)
- [7 步打造你的第一個 AI Agent](walkthroughs/build-first-agent-in-7-steps.md)

# 角色練習

- [研究人員](branches/for-researcher.md)
- [開發者](branches/for-developer.md)
- [學生](branches/for-student.md)
- [教師](branches/for-teacher.md)
- [知識工作者](branches/for-knowledge-worker.md)

# 規範

- [風格指南](resources/style-guide.md)
- [貢獻指南](CONTRIBUTING.md)
EOF

"$PYTHON_BIN" scripts/build-mdbook-links.py stage
mdbook build
"$PYTHON_BIN" scripts/build-mdbook-links.py finish
echo "Built book/dist/index.html"

if [[ "${1:-}" == "--serve" ]]; then
  "$PYTHON_BIN" -m http.server 3000 --bind 127.0.0.1 --directory book/dist
fi
