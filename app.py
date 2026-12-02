import os
from datetime import datetime

from flask import Flask, redirect, render_template_string, request, url_for
from markupsafe import escape

app = Flask(__name__)

visits = 0
messages = []

PAGE = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>子昂的第一个动态网站</title>
<style>
  body { font-family: sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; line-height: 1.7; color: #222; }
  h1 { font-size: 26px; }
  .card { background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 8px; padding: 16px; margin: 16px 0; }
  input { padding: 8px; margin: 4px 0; width: 100%; box-sizing: border-box; }
  button { padding: 8px 20px; background: #1f883d; color: #fff; border: 0; border-radius: 6px; cursor: pointer; }
  li { margin: 6px 0; }
</style>
</head>
<body>
  <h1>🎉 网站跑起来了！</h1>
  <div class="card">
    <p>这一行是服务器<b>实时生成</b>的当前时间：<b>{{ now }}</b></p>
    <p>你是第 <b>{{ visits }}</b> 位访客（计数器存在服务器内存里，刷新页面就会 +1）。</p>
    <p>能显示实时时间、能计数、能接收留言 —— 这就是“动态网站”和静态页面的区别。</p>
  </div>
  <h2>留言板</h2>
  <form method="post" action="/say">
    <input name="name" placeholder="你的名字" required maxlength="30">
    <input name="text" placeholder="说点什么" required maxlength="200">
    <button type="submit">留言</button>
  </form>
  <ul>
    {% for m in messages %}
    <li><b>{{ m.name }}</b>：{{ m.text }}</li>
    {% endfor %}
  </ul>
</body>
</html>
"""


@app.route("/")
def index():
    global visits
    visits += 1
    return render_template_string(
        PAGE,
        now=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        visits=visits,
        messages=list(reversed(messages)),
    )


@app.route("/say", methods=["POST"])
def say():
    name = str(escape(request.form.get("name", "匿名")))[:30]
    text = str(escape(request.form.get("text", "")))[:200]
    if text:
        messages.append({"name": name, "text": text})
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
