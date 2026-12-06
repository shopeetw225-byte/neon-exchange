# 用原型生成 GitHub Pages 版 index.html：补完整网页外壳、填 Firebase 设定、藏掉快进测试按钮
# 用法：python3 build.py            （没有 firebase-config.json 就先单机）
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "霓虹交易所原型.html"), encoding="utf-8").read()
cfg_path = os.path.join(here, "firebase-config.json")
cfg = json.load(open(cfg_path, encoding="utf-8")) if os.path.exists(cfg_path) else None
assert src.count("  const FB_CONFIG = null;") == 1
if cfg:
    src = src.replace("  const FB_CONFIG = null;", "  const FB_CONFIG = " + json.dumps(cfg, ensure_ascii=False) + ";")
old = '<h2 class="h-cyan">原型测试</h2>'  # 12-06 一号文字精简后标题没有副标了
assert src.count(old) == 1
src = src.replace(old, '<h2 class="h-cyan">存档 <span>清空后从 5 万重新开始，联机名片和借款不会清掉</span></h2>')
cut = src.index("</style>") + len("</style>")
head, body = src[:cut], src[cut:]
head = head.replace("<style>", "<style>\n#ff1h, #ff8h, #ffDue, #ffSeason { display: none; }\nbody { background-color: #120c0a; }", 1)
html = ('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%277%27 fill=%27%233a2416%27/%3E%3Cpath d=%27M6 22l6-7 5 4 9-11%27 stroke=%27%23f2c14e%27 stroke-width=%273%27 fill=%27none%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27/%3E%3C/svg%3E">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<meta name="description" content="霓虹交易所：炒股为主的放置小游戏，可以和朋友互相借钱。游戏里的钱只是分数，不能充值也不能提现。">\n'
        + head + "\n</head>\n<body>" + body + "\n</body>\n</html>\n")
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(html)
print("index.html 已生成，联机", "已开" if cfg else "未开（没有 firebase-config.json）")
