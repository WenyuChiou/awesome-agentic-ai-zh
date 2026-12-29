<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 路线 C｜同事敢用你做的比价工具吗？

<a id="路线-b同事敢用你做的比价工具吗"></a>

在 GitHub 打开这份教材的项目主页，选择正在阅读的分支，再点 **Code → Download ZIP**。解压后找到 `examples/capstone/quotation-review`。`materials` 和 `builder` 两个文件夹要放在同一级。路线 A、B 的练习包只有数据。

三个语言版本共用同一个程序。它读取 `materials/zh-TW` 里的繁体中文练习邮件和丙家商品页。想看简体中文，可以在 `materials/zh-Hans` 里按邮件编号对照。甲家 Q17 的原始条件已由人工录入。读不到丙家商品页时，预览会显示 `unavailable`。

在 `builder` 文件夹打开终端，用 Python 3.11 以上版本运行第一批。预览和评分只用标准库，无需账号，离线即可运行。

```powershell
python starter.py
python starter.py score --save
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 starter.py
python3 starter.py score --save
```

</details>

用 `uv` 装 Python 的话，把 `python` 或 `python3` 换成 `uv run --python 3.12 python`。下一节的命令也一样。

先看 [E08](../materials/zh-Hans/batch-1/E08.txt)。甲家每个 U 盘从 90 降到 85 元，120 个含运费共 **10,500 元新台币**。再找乙家的 `B_total`，屏幕上还是 `null`，说明程序还没算出总额。这就是初始程序答错的第 `D2` 题。沿用上周的表格答对 **2/5**，初始程序答对 **4/5**。

`--save` 会把每题的答案存到 `.cache/dev-before.json`。改程序前存一次就够了。如果文件已经存在，程序会保留原文件。

## 先补乙家的报价

1. 在 `quote_rules.py` 找到两个 `TODO`。对照 [E10](../materials/zh-Hans/batch-1/E10.txt)，原文里的 `10 支一盒` 就是每盒 10 个，每盒 800 元，免运费。要买 120 个，得买几盒？算出含运费的总额 `B_total`。邮件里只说今天可以发货，所以 `B_arrival` 先留 `null`。
2. 再运行 `python starter.py preview --batch 2`（macOS / Linux 用 `python3 starter.py preview --batch 2`）。这条命令会一起读取两批邮件。打开 [E18](../materials/zh-Hans/batch-2/E18.txt)。乙家后来保证几点能送到？让新版保留原价，更新到货时间。日期用台北时间 `YYYY-MM-DD HH:MM`。
3. 改好 `VERSION`，运行 `python starter.py score --compare --trials 2`（macOS / Linux 用 `python3 starter.py score --compare --trials 2`）。程序会运行两次，每题都跟刚保存的答案比。记下哪题答错了、为什么、怎么改。

    原来答对，改完却答错了，这叫**退步（regression，也叫回归）**。比如你补了乙家的报价，却忘了算甲家的折扣。这时第 `D1` 题就会显示 `regression` 为 `true`。省略 `--compare` 时，对照的是上周的表格。

4. 改好程序，先保存这一版，再运行 `python starter.py score --split final`（macOS / Linux 用 `python3 starter.py score --split final`）。最后 3 题各用一组新邮件。题目是公开的，如果看过题目才改程序，就换新题再测。这 8 题只评程序规则。

## 先拒绝一次，再试着批准

第一次安装软件包？先关闭 Excel。在这个文件夹里创建独立的 Python 环境。后面都用同一个终端。用 `uv` 的话，第一行换成 `uv venv --python 3.12 --seed .venv`，其他几行照着输入。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install openpyxl==3.1.5
python starter.py stage
python starter.py approve
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install openpyxl==3.1.5
python3 starter.py stage
python3 starter.py approve
```

</details>

建议一次只让一个人编辑这个文件。运行 `stage` 后，可以打开 `.cache/review.json`。里面列出甲家的版本（E8）、单价（G8）、来源（M8）和核对时间（N8）。`E8` 是单元格，`E08` 是邮件编号。

批准后，示例只会把这四个单元格写入练习副本。刚才算出的乙家总额和到货时间仍然只在预览里。接下来需要你补上乙家的写入、历史报价和周报，并记录中断后如何恢复。程序没有连接邮箱，也不会定时运行、发邮件或下单。

1. 先按 Enter 拒绝。检查原表有没有变。
2. **试一次中断。** 把 `.cache/review.json` 改名为 `paused.json`，再运行 `python starter.py approve`。找不到原清单时，程序应该停下来，不能写表。记下错误信息。
3. 再运行 `python starter.py stage` 生成新清单。运行 `python starter.py approve`，逐格核对后，按屏幕提示输入 `APPLY` 和本次识别码。记下怎么恢复，以及哪些单元格变了。

如果邮件或表格又有变动，请重新运行 `stage`，再核对一次。

批准后，程序先验证临时内容，保留 `.cache/before.xlsx`，再一次替换 `.cache/practice.xlsx`。原始 `quotes.xlsx` 保持不变。中断时先检查副本再运行 `stage`，已完成会显示 `No changes`。在 Excel 重新打开副本，核对 K8 重算结果和 O8 备注。

第一次拒绝时还没有写入副本，打开原表看 K8，应该仍是 11,100。批准后打开副本，等公式重新计算，K8 应为 10,500，O8 仍是原来的收货备注。

## 选做｜请模型读一封信

把 E10 粘贴给助手，再问它这个问题。

~~~text
只读 E10，列出每盒数量、每盒价格和是否承诺到货。哪句原文支持你的判断？
~~~

程序用固定的 E10 片段要求 JSON，只显示建议，与评分和写入分开。

<details markdown="1">
<summary>本地版｜Ollama（默认）</summary>

```powershell
python -m pip install -r requirements.txt
ollama pull qwen3.5:4b
python starter.py suggest
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m pip install -r requirements.txt
ollama pull qwen3.5:4b
python3 starter.py suggest
```

</details>

先启动 Ollama。离线流程和本地模型每次与全程的模型 API 费均为 $0，下载、计算与电力另计。

</details>

<details markdown="1">
<summary>云端版｜选用 Anthropic 比较</summary>

先安装 `requirements.txt`，在环境变量设置 `ANTHROPIC_API_KEY`。只在同意将这段虚构文字传到云端后，才运行 `python starter_anthropic.py`。每次调用 `claude-haiku-5-5` 一次，最多 512 个输出 token，无自动重试。完整比较运行一次云端，按账号的实际输入与输出计费，重跑另计。

**费用估算**　一轮只调用一次。假设输入 500、输出 512 个 token，单次约 US$0.000306，整轮也是 US$0.000306。按 [Anthropic 标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，输入不超过 100,000 个 token 时，每百万输入 US$0.10、输出 US$0.50。

<small>Anthropic 模型代号与费率核查 · 2026-12-19 UTC</small>

第一次设置密钥？[Stage 1 的云端版说明](../../../../stages/01-llm-basics.zh-Hans.md#想用程序问模型吗选读)里有 PowerShell 和 macOS／Linux 的命令。在同一个终端设置好密钥，确认愿意发送练习文本后，再运行下面两行。

```powershell
python -m pip install -r requirements.txt
python starter_anthropic.py
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m pip install -r requirements.txt
python3 starter_anthropic.py
```

</details>

</details>

```powershell
python test.py
python test_anthropic.py
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 test.py
python3 test_anthropic.py
```

</details>

`python test.py` 和 `python test_anthropic.py` 用模拟回复检查格式，无法判断真实模型质量。回到[专题要求](../../../../CAPSTONE.zh-Hans.md#track-b-project)或参考 [C4 批准与恢复](../../../stage-7/06-safe-execution/README.zh-Hans.md)。
