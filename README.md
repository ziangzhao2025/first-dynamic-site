# first-dynamic-site

赵子昂的第一个动态网站示例：Flask 后端，部署在 Render 免费版上。

功能：
- 首页显示服务器实时生成的时间
- 访问计数器（服务器内存）
- 可以提交的留言板（服务器内存，重启/休眠后清空）

本地运行：

```bash
pip install -r requirements.txt
python app.py
```

Render 部署设置：

- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Instance Type: Free
