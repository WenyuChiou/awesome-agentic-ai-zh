"""
选做：把翻公告的助手做成聊天网页（本地版，用 Ollama）

跑法：
    python -m pip install "gradio>=6,<7"
    python web.py
    python web.py share    多打印一个网址，朋友用手机也打得开，要输入密码

照着做完的 my_web.py 就像这样，卡住时可以对照。这里用的是原本的规则。
"""

import secrets
import sys

from starter import RULES, answer, search, source


def chat(question, history, answer=answer, search=search):
    """朋友每问一次，就跑一次：翻公告、请模型回答、附上出处。"""
    print("有人问：", question)
    found = search(question)
    reply = answer(RULES, found, question)
    return reply + "\n\n翻到：" + "、".join(source(chunk) for chunk in found)


def main():
    import gradio

    page = gradio.ChatInterface(
        chat,
        title="出游小助手",
        examples=["星光馆周日几点开门？", "可以带盒饭吗？", "星光馆门票多少钱？"],
        analytics_enabled=False,  # 不回传使用统计
    )
    if "share" not in sys.argv:
        page.launch()
        return
    password = secrets.token_hex(4)  # 每次都换一个
    print("账号 friend，密码", password)
    page.launch(share=True, auth=("friend", password))


if __name__ == "__main__":
    main()
