---
title: 在 VS Code 里用 Copilot Chat 接 DeepSeek
audience: both
status: active
summary: 安装 VS Code 和 Copilot Chat，用 Custom Endpoint 接入 DeepSeek，发测试并核对模型、推理档位和 Key 的存放。
---
前几讲用 Codex 和 DeepSeek Harness 接 DeepSeek。这一讲换一个入口：在 VS Code 的 Chat 里用同一个 DeepSeek Key。两者不必二选一：写课程网站、LaTeX 或代码时，VS Code 更顺手；平时问问题、跑插件，Harness 更直接。

先完成[AI 入门与基础第 1 讲](01-models-and-tools.md)，手里有自己的 DeepSeek API Key。这一讲不需要 Harness，也不需要买 GitHub Copilot 订阅。

### 1. 安装 VS Code

1. 打开 [VS Code 下载页](https://code.visualstudio.com/download)，选 macOS。Apple 芯片的 Mac 选 Apple silicon，Intel 芯片的 Mac 选 Intel（不确定就选 Universal）；下载后把应用拖进「应用程序」。
2. 打开 VS Code。如果侧边栏没有 Chat 图标，打开扩展视图，搜索并安装 GitHub Copilot Chat（发布者 GitHub）。装完重开 VS Code。
3. 打开 Chat。如果提示登录 GitHub，按提示登录自己的免费账户；这一讲只用 Chat 和 BYOK，不需要 Copilot 付费计划。登录后仍看不到 Chat 时，先更新 VS Code 再试。

### 2. 打开 Language Models editor

1. 按 `⇧⌘P（Shift + Command + P）` 打开命令面板，输入 `Chat: Manage Language Models`，选中它。
2. 也可以在 Chat 输入框的模型选择器里点齿轮图标，进入同一个编辑器。
3. 这个编辑器会列出当前可用的模型；下一步从这里添加 DeepSeek。

### 3. 添加 Custom Endpoint

1. 点 **Add Models**，选 **Custom Endpoint**。
2. 组名（group name）填 `DeepSeek`。这个组名会出现在模型选择器和下面的配置里。
3. 显示名填 `DeepSeek`，API Key 粘贴自己的 DeepSeek Key（不是课里的示例）。
4. API type 选 **Chat Completions**。
5. VS Code 会打开 `chatLanguageModels.json`。先不要关。

### 4. 编辑配置

向导会先写好 provider 外壳和 `apiKey`。**保留 `apiKey` 那一行**，只替换 `models` 数组；需要 Copilot CLI 的话，再加第二段。

```json
[
  {
    "name": "DeepSeek",
    "vendor": "customendpoint",
    "apiKey": "${input:deepseekApiKey}",
    "apiType": "chat-completions",
    "models": [
      {
        "id": "deepseek-flash",
        "name": "DeepSeek V4.1 Flash",
        "url": "https://api.deepseek.com/chat/completions",
        "toolCalling": true,
        "vision": true,
        "maxInputTokens": 917504,
        "maxOutputTokens": 131072,
        "thinking": true,
        "supportsReasoningEffort": ["none", "low", "high", "max"],
        "reasoningEffortFormat": "chat-completions"
      },
      {
        "id": "deepseek-v4-pro",
        "name": "DeepSeek V4 Pro",
        "url": "https://api.deepseek.com/chat/completions",
        "toolCalling": true,
        "vision": false,
        "maxInputTokens": 917504,
        "maxOutputTokens": 131072,
        "thinking": true,
        "supportsReasoningEffort": ["none", "low", "high", "max"],
        "reasoningEffortFormat": "chat-completions"
      }
    ]
  },
  {
    "name": "Copilot",
    "vendor": "agent-host-copilotcli",
    "settings": {
      "customendpoint/DeepSeek/deepseek-flash": {
        "thinkingLevel": "low"
      }
    }
  }
]
```

几个容易错的地方：

- `apiKey` 这一行只是示意。你文件里那一行是 VS Code 生成的 secret 引用，可能是一长串 `chat.lm.secret...`；**不要改成明文 Key，也不要把这一行发出来**。
- `maxInputTokens + maxOutputTokens` 不能超过模型的上下文。这里 `917504 + 131072 = 1,048,576`，正好 1M；想多留输出，就把输入调小。
- `maxOutputTokens` 这里留 128K，不是模型的输出上限；够用即可，调大要同时调小输入。
- `vision` 是模型能力：Flash 支持图片，V4 Pro 不支持；不要把 Pro 的 `vision` 改成 `true`。
- 第二段是给 Copilot CLI 的 agent host 用的，不是 Chat 选模型的必需项；只用 Chat 可以整段删掉。保留时，`customendpoint/DeepSeek/deepseek-flash` 要和第一段的组名、模型 `id` 对上。
- `supportsReasoningEffort` 的 `none/low/high/max` 来自当前可用的配置；VS Code 或 DeepSeek 升级后，以实际下拉项为准。

保存文件。

### 5. 选模型并测试

1. 回到 Chat。如果模型没出现，按 `⇧⌘P` 运行 `Developer: Reload Window`，再打开模型选择器。
2. 选 **DeepSeek V4.1 Flash**。
3. 发一句测试，例如：「用三句话说明你现在是什么模型，以及你能做什么。」
4. 贴一张**不涉及个人信息**的图片，问「这张图里有什么？」确认 Flash 能看图。
5. 切到 **DeepSeek V4 Pro**，再贴同一张图；它没有图片能力，确认这一点。
6. 打开 [DeepSeek 开放平台](https://platform.deepseek.com/)，在用量页核对这次测试的 token 和余额。

### 6. 推理档位和用量

1. 在模型选择器里，点模型名旁的 `>` 打开 Thinking Effort。
2. 选 `low` 发一次，再选 `high` 发同一道题；比较回复长度、速度和用量。
3. 回开放平台看两次的 token 差异。档位越高，思考 token 越多，费用越高。

模型能力、价格和上下文以 [DeepSeek 模型与价格页](https://api-docs.deepseek.com/quick_start/pricing/) 为准；VS Code 的字段说明见 [Language Models](https://code.visualstudio.com/docs/copilot/customization/language-models) 和 [Custom Endpoint](https://code.visualstudio.com/docs/agent-customization/model-providers)。

### 7. Key 和配置的边界

- `chatLanguageModels.json` 只放在本机，**不要提交到仓库**，也不要截图发群。
- 文件里只有 secret 引用，不等于 Key 本身；但引用和本机设置也不适合公开。
- 要把配置分享给别人时，把 `apiKey` 换成 `${input:...}` 占位符，删掉第二段 Copilot CLI 设置，并让对方用自己的 Key。
- 真实 Key 不放进聊天、截图、课程仓库或共享文档；需要重装时，重新在 VS Code 里输入。

### 8. 排错

| 现象 | 先查 |
|---|---|
| 模型选择器里没有 DeepSeek | 保存 JSON，运行 `Developer: Reload Window`；确认 `toolCalling: true`；用 Copilot harness 时确认 `chat.agentHost.byokModels.enabled` 已启用 |
| 401 或 403 | Key 是否有效、余额是否够；不要把 Key 贴到聊天里排查 |
| 404 | `url` 是否完整到 `/chat/completions`，`apiType` 是否为 `chat-completions` |
| 图片发不出去 | 当前模型是否为 Flash；`vision` 是否为 `true` |
| 没有 Thinking Effort | `thinking`、`supportsReasoningEffort`、`reasoningEffortFormat` 是否都写了 |
| 回复很慢或费用偏高 | 换回 Flash、把 effort 降到 low、缩短上下文；回开放平台看用量 |

- [ ] VS Code 装好，Chat 能打开。
- [ ] Language Models editor 能打开。
- [ ] Custom Endpoint 里能看到 DeepSeek 两个模型。
- [ ] Flash 文本测试通过，图片测试通过；V4 Pro 确认不支持图片。
- [ ] 在开放平台看到这次测试的用量。
- [ ] `chatLanguageModels.json` 只在本机，没有提交或截图。
