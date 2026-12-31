"""
選做：把翻公告的助手做成聊天網頁（本機版用 Ollama，不用錢）

跑法：
    python -m pip install "gradio>=6,<7"
    python web.py
    python web.py share    多印一個網址，朋友用手機也打得開，要輸入密碼
    python web.py cloud    改用 Anthropic，每題先預留 $0.002，只在自己的電腦開

照著做完的 my_web.py 就像這樣，卡住時可以對照。這裡用的是原本的規則。
"""

import secrets
import sys

from starter import RULES, answer, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def chat(question, history, answer=answer, search=search):
    """朋友每問一次，就跑一次：翻公告、請模型回答、附上出處。"""
    print("有人問：", question)
    found = search(question)
    reply = answer(RULES, found, question)
    return reply + "\n\n翻到：" + "、".join(source(chunk) for chunk in found)


def pick_answer(words):
    """平常用本機模型。加上 cloud 就改用 Anthropic。"""
    if "cloud" not in words:
        return answer
    if "share" in words:
        sys.exit("雲端版的每一題都算你的錢，所以不能開對外網址。")
    import anthropic
    from starter_anthropic import make_answer

    return make_answer(anthropic.Anthropic())


def main():
    model = pick_answer(sys.argv)
    import gradio

    page = gradio.ChatInterface(
        lambda question, history: chat(question, history, model),
        title="出遊小助手",
        examples=["星光館週日幾點開門？", "可以帶便當嗎？", "星光館門票多少錢？"],
        analytics_enabled=False,  # 不回傳使用統計
    )
    if "share" not in sys.argv:
        page.launch(share=False)  # 只在自己的電腦開
        return
    password = secrets.token_hex(4)  # 每次都換一組
    print("帳號 friend，密碼", password)
    page.launch(share=True, auth=("friend", password))


if __name__ == "__main__":
    main()
