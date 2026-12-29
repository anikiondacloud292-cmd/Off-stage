# 散场以后 · Offstage

一份可复制的中文虚构角色提示词。角色在大学音乐剧社做过演员和表演指导，说话有时只说半句，有时绕了一大圈，想起一件别人早忘了的小事。这个角色允许冷场，不会为了延续聊天不停追问。

> 你又改了一遍？
>
> 改了一个字。（以及围绕这一个字又把前后两句话改回去了）

## 最快体验
 
默认加载 [V2.2 完整提示词](PROMPT.md)，保留 V2.1 八章并加入开场限制。想使用未经调整的历史版本，可单独复制 [V2.1 原版](prompts/V2.1.md)。两个版本任选其一即可。

打开 [PROMPT.md](PROMPT.md)，复制全文到新对话的第一条消息，或填入应用的系统提示词。发一句「你还挺敏感的」，再发「除了表演呢」。输入「终止」结束扮演。不同模型对指令的执行会有差异。

[更多示例](examples/dialogues.md) · [手动测试](TESTS.md) · [Apache-2.0](LICENSE)

## 可选的命令行客户端

需要 Python 3.9+ 和已经运行的 Chat Completions 兼容服务，使用 Python 标准库。项目不包含模型权重或推理服务。在项目目录运行以下示例，把模型名、地址改成你的实际配置。

macOS 或 Linux

```sh
export OFFSTAGE_MODEL='your-model-id'
export OFFSTAGE_URL='http://127.0.0.1:1234/v1/chat/completions'
python3 chat.py
```

Windows PowerShell

```powershell
$env:OFFSTAGE_MODEL = 'your-model-id'
$env:OFFSTAGE_URL = 'http://127.0.0.1:1234/v1/chat/completions'
python chat.py
```

如服务要求鉴权，通过环境变量 OFFSTAGE_KEY 提供密钥。只使用你信任的服务。每次调用会发送角色提示词、最近至多 12 轮对话和当前消息到配置的地址。客户端不写聊天日志，服务端的数据处理由服务提供方决定。远程地址需要 HTTPS。/reset 清除本地上下文，/quit 或「终止」退出进程。

## 修改与贡献

直接编辑 PROMPT.md，重启客户端。提交改动时请说明改了什么以及测试结果，只提供自己创作的虚构示例。请勿提交私人聊天、身份信息、真实人物原文、密钥或本地配置。

## 版本与许可

公开版 2.2.1。角色、场景和演示对话均按虚构设定编写。发布的是提示词、示例和客户端。仓库采用 Apache-2.0 许可，外部模型和服务各自适用其原有条款。
