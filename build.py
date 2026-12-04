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
old = '原型测试 <span>正式版没有这些按钮，只是方便试长线流程</span>'
assert src.count(old) == 1
src = src.replace(old, '存档 <span>清空后从 1 万重新开始，联机名片和借款不会清掉</span>')
cut = src.index("</style>") + len("</style>")
head, body = src[:cut], src[cut:]
head = head.replace("<style>", "<style>\n#ff1h, #ff8h, #ffDue, #ffSeason { display: none; }\nbody { background-color: #120c0a; }", 1)
html = ('<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<meta name="description" content="霓虹交易所：炒股为主的放置小游戏，可以和朋友互相借钱。游戏里的钱只是分数，不能充值也不能提现。">\n'
        + head + "\n</head>\n<body>" + body + "\n</body>\n</html>\n")
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(html)
print("index.html 已生成，联机", "已开" if cfg else "未开（没有 firebase-config.json）")
