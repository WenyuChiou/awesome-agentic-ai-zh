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
- [Stage 1 — LLM 入門](stages/01-llm-basics.md)
- [Stage 2 — Prompt 設計](stages/02-prompt-engineering.md)

# Track A — 使用 CLI Agent

- [A1 — 選一個 CLI Agent](tracks/cli/A1-cli-intro.md)
- [A2 — 建立可重複流程](tracks/cli/A2-cli-workflow.md)
- [A3 — 接進真實工作](tracks/cli/A3-cli-production.md)

# Track B — 打造 Agent

- [Stage 3 — 工具使用與第一個 Agent Loop](stages/03-tool-use-and-hello-agent.md)
- [Stage 4 — Workflow Graph 與 Agent 框架](stages/04-agent-frameworks.md)
- [Stage 5 — Claude Code 生態（兩軌共用）](stages/05-claude-code-ecosystem.md)
- [Stage 6 — 記憶與 RAG](stages/06-memory-rag.md)
- [Stage 7 — Agent 上線工程：可測、可看、可停、可恢復](stages/07-multi-agent-production.md)
- [Stage 7.5 — 進階概念（選讀）](stages/07.5-advanced-agentic-concepts.md)
- [Stage 8 — Agent 操作介面（兩軌共用）](stages/08-agent-interfaces.md)

# 實作

- [7 步打造你的第一個 AI Agent](walkthroughs/build-first-agent-in-7-steps.md)
- [結業專題](CAPSTONE.md)

# 按角色選讀

- [研究人員](branches/for-researcher.md)
- [開發者](branches/for-developer.md)
- [教師](branches/for-teacher.md)
- [知識工作者](branches/for-knowledge-worker.md)
- [日常使用者](branches/for-everyday-users.md)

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
