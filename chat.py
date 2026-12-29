"""A small terminal client for a trusted Chat Completions endpoint."""
import json
import os
from pathlib import Path
from urllib import request, error
from urllib.parse import urlsplit

PROMPT = Path(__file__).with_name("PROMPT.md").read_text(encoding="utf-8")
STOP = {"终止", "退出模拟", "暂停模拟", "/quit"}

def ask(messages):
    url = os.getenv("OFFSTAGE_URL", "http://127.0.0.1:1234/v1/chat/completions")
    u = urlsplit(url)
    if not u.hostname or u.username or u.password or not (
        u.scheme == "https" or (u.scheme == "http" and u.hostname in {"127.0.0.1", "localhost", "::1"})
    ):
        raise ValueError("endpoint")
    headers = {"Content-Type": "application/json"}
    if os.getenv("OFFSTAGE_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OFFSTAGE_KEY"]
    data = json.dumps({"model": os.environ["OFFSTAGE_MODEL"], "messages": messages,
                       "stream": False}).encode()
    class NoRedirect(request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None
    req = request.Request(url, data=data, headers=headers)
    with request.build_opener(NoRedirect).open(req, timeout=90) as response:
        result = json.load(response)["choices"][0]["message"]["content"]
        if not isinstance(result, str) or not result.strip():
            raise ValueError("content")
        return result

def main():
    if not os.getenv("OFFSTAGE_MODEL"):
        raise SystemExit("请先设置 OFFSTAGE_MODEL，详见 README.md")
    history = []
    print("散场以后 · 虚构角色 | /reset 清空 | /quit 退出")
    while True:
        line = input("你 > ").strip()
        if line.rstrip("。.!！") in STOP:
            return
        if line == "/reset":
            history.clear()
            continue
        if not line:
            continue
        turn = {"role": "user", "content": line}
        try:
            reply = ask([{"role": "system", "content": PROMPT}] + history[-24:] + [turn])
        except error.HTTPError as exc:
            print("HTTP", exc.code, "请检查地址、权限和模型名。")
            continue
        except (OSError, ValueError, KeyError, IndexError, TypeError):
            print("请求失败，请检查服务地址、连接和响应格式。")
            continue
        print("阿幕 >", reply)
        history = (history + [turn, {"role": "assistant", "content": reply}])[-24:]

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
