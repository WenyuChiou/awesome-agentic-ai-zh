"""
選做：把翻公告的助手做成聊天網頁（本機版，用 Ollama）

跑法：
    python -m pip install "gradio>=6,<7"
    python web.py
    python web.py share    多印一個網址，朋友用手機也打得開，要輸入密碼

照著做完的 my_web.py 就像這樣，卡住時可以對照。這裡用的是原本的規則。
"""

import secrets
import sys

from starter import RULES, answer, search, source


def chat(question, history, answer=answer, search=search):
    """朋友每問一次，就跑一次：翻公告、請模型回答、附上出處。"""
    print("有人問：", question)
    found = search(question)
    reply = answer(RULES, found, question)
    return reply + "\n\n翻到：" + "、".join(source(chunk) for chunk in found)


def main():
    import gradio

    page = gradio.ChatInterface(
        chat,
        title="出遊小助手",
        examples=["星光館週日幾點開門？", "可以帶便當嗎？", "星光館門票多少錢？"],
        analytics_enabled=False,  # 不回傳使用統計
    )
    if "share" not in sys.argv:
        page.launch()
        return
    password = secrets.token_hex(4)  # 每次都換一組
    print("帳號 friend，密碼", password)
    page.launch(share=True, auth=("friend", password))


if __name__ == "__main__":
    main()
