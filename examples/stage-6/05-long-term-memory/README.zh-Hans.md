<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 5：记住一项偏好

← 回到 [C2 — 查资料、记偏好](../../../stages/06-memory-rag.zh-Hans.md#练习-5long-term-memory)

假设你用英语告诉助手“我住在台北，比起 JavaScript，我更喜欢 Python”。

> `I live in Taipei and I prefer Python over JavaScript.`

程序看到 `I live` 或 `I prefer` 这样的英文短语，就会把整句话保存到磁盘。只写中文时，这条规则不会触发。

下次打开程序，能从同一个数据库找回这项偏好吗？这就是这道题要验证的 **Long-term memory（长期记忆）**。

## 📌 学习目标

- 分清楚 **chat history**、**working memory**、**long-term memory**。
- 用 Chroma 的 `PersistentClient` 保存一项用户偏好。
- 重新打开同一个数据库后找回记忆。
- 把相关记忆放进 system prompt，而不是把全部历史都塞进去。

## 🔑 核心词

| 核心词 | 白话意思 |
|---|---|
| **Working memory** | 这次任务眼前正在用的少量信息 |
| **Long-term memory** | 跨程序重开或跨 session 仍保留的信息 |
| **Recall** | 用现在的问题找回相关记忆 |
| **Memory policy（记忆规则）** | 决定什么能记、要更新、要忘记、谁能读 |

## 📚 必读与学习资源

- ★★★★★ [Chroma `PersistentClient` 官方文档](https://docs.trychroma.com/reference/python/client)：本练习真正保存到磁盘的基础。
- ★★★★★ [LangGraph Memory 官方概念页](https://docs.langchain.com/oss/python/concepts/memory)：分清楚 thread 与跨 thread 记忆。
- ★★★★☆ [Mem0](https://github.com/mem0ai/mem0)：fact extraction、更新与删除的成熟项目。
- ★★★★☆ [Letta Code](https://github.com/letta-ai/letta-code)：现行 stateful agent 与 working／archival memory 的完整实现。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.2 节** 介绍助手怎么管理记忆。你可以对照这道题，想想用户改变偏好后，应该更新哪条记录。

<sub>资料核查：2026-08-30 UTC。</sub>

<a id="-path-aollama本机免费"></a>
## ▶️ 本地版（Ollama、免费）

在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-6/05-long-term-memory`。接着粘贴命令。

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

程序把数据保存在 `.stage06-memory`，API 费用是 **$0**。看第三轮的 `recalled:`，找找提到 Python 的原句。这说明程序能在对话中找回偏好。不过，程序每次启动都会再说一遍同样的话。想确认它重启后还记不记得上次的偏好，可以看下面的离线测试。

<details markdown="1">
<summary>云端版（Anthropic）</summary>

只用练习数据就好。

程序会把找到的记忆连同问题一起发给 Claude。这些文字都计入输入用量。

这道题默认用 `claude-haiku-4-5`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

如果这个账号只用来练习，建议先设置较低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如账号允许的话，可以先设为 1 美元。如果用的是共享账号，建议先和管理员确认预算，以免调整上限影响其他人。

<small>模型与费率核查 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

根据你使用的终端选择一组。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎么用 Bash 设置密钥？</summary>

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

在同一个窗口运行练习。

```powershell
python starter_anthropic.py
```

</details>

**C2 的五个选做练习要花多少钱？** 在自己的电脑上做完五道题，模型 API 费用都是 **$0**，但仍然需要下载时间、硬盘空间和电费。想试云端版，可以先选一道题，看看把文字转成向量或请模型回答花了多少钱，再决定要不要继续。

## ✅ 不写入项目文件夹、不连 API 的检查

```powershell
python test.py
python test_anthropic.py
```

运行 `python test.py` 后，看看输出。其中有一项 `test_persistent_store_survives_new_process`。这个测试用 `PersistentClient` 在临时文件夹创建数据库。第一个 Python 程序写入 `User prefers Python.` 后结束，第二个重新打开同一个数据库，直接读取这句话。测试结束后，临时文件夹会自动删除。

## 记忆流程

```text
用户说话
  → 判断值不值得记
  → remember() 写入磁盘
  → 下次问题先 recall()
  → 只把相关记忆放进 prompt
```

```python
memory = MemoryStore(path=".stage06-memory")
memory.remember("User prefers Python.")
recalled = memory.recall("Which language should I learn?")
```

## Chat history 和长期记忆不是同一件事

| 比较 | Chat history | Long-term memory |
|---|---|---|
| 用途 | 保持眼前对话连续 | 下次还记得重要事实 |
| 放哪里 | 当前 messages | 磁盘或外部数据库 |
| 怎么读 | 最近几轮直接放进 prompt | 先搜索，再取少量相关内容 |
| 风险 | prompt 变太长 | 记错人、记过期数据、删不干净 |

如果用户改变了想法，旧偏好怎么办？选读[记忆的更新与删除](../../../resources/agent-memory.zh-Hans.md#-一笔-memory-的生命周期)。正式上线前，记忆规则还要说明如何取得同意、隔离不同用户的数据、设置保存期限和保留审计记录。

<details markdown="1">
<summary>常见问题与上线前的准备</summary>

- 不要每句都存；先判断是否真的值得长期保留。
- 同一事实重复出现时，要去重或更新，不要一直新增。
- 用户搬家或改偏好时，要让新记忆取代旧记忆。
- 每位用户必须有独立 namespace，不能互相看到数据。
- 用户要求删除时，要能找到所有副本并确实删除。
- 需要完整生命周期时，再评估 Mem0、Letta 或 LangGraph persistence。

</details>

完成后，回到 [C2](../../../stages/06-memory-rag.zh-Hans.md) 做成功检查，再前往 [C3](../../../stages/04-agent-frameworks.zh-Hans.md)。
