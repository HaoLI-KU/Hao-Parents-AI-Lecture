---
title: Use Copilot Chat in VS Code with DeepSeek
summary: Install VS Code and Copilot Chat, connect DeepSeek through a Custom Endpoint, send a test, and check the model, the effort level and where your key is kept.
zh_hash: 1cfe5de46a
---
In the earlier lessons, you used DeepSeek through Codex and DeepSeek Harness. This lesson gives you another way in: Chat in VS Code, using the same DeepSeek key. You don't have to pick one or the other. VS Code is handier when you're working on the course website, LaTeX or code. Harness is more direct for everyday questions and for running plugins.

Before you start, finish [Lesson 1 of Getting started with AI](01-models-and-tools.md), so that you have your own DeepSeek API key. You don't need Harness for this lesson, and you don't need to buy a GitHub Copilot subscription.

### 1. Install VS Code

1. Open the [VS Code download page](https://code.visualstudio.com/download) and choose macOS: **Apple silicon** for an Apple silicon Mac, **Intel** for an Intel Mac (if you're not sure, choose **Universal**). When it has downloaded, drag the app into Applications.
2. Open VS Code. If there's no Chat icon in the sidebar, open the Extensions view, search for GitHub Copilot Chat (publisher: GitHub) and install it. Restart VS Code once it's installed.
3. Open Chat. If it asks you to sign in to GitHub, follow the steps and sign in with your own free account. This lesson only uses Chat and BYOK (bring your own key), so you don't need a paid Copilot plan. If you still can't see Chat after signing in, update VS Code and try again.

### 2. Open the Language Models editor

1. Press `⇧⌘P (Shift + Command + P)` to open the Command Palette. Type `Chat: Manage Language Models` and select it.
2. Or, in the model picker in the Chat input box, click the gear icon. It opens the same editor.
3. The editor lists the models you can use now. In the next step, you'll add DeepSeek here.

### 3. Add a Custom Endpoint

1. Click **Add Models**, then choose **Custom Endpoint**.
2. For the group name, enter `DeepSeek`. This name will appear in the model picker and in the configuration below.
3. For the display name, enter `DeepSeek`. For the API key, paste your own DeepSeek key (not an example from the lesson).
4. For API type, choose **Chat Completions**.
5. VS Code opens `chatLanguageModels.json`. Leave it open for now.

### 4. Edit the configuration

The wizard has already written the basic provider entry and the `apiKey` line. **Keep the `apiKey` line** and replace only the `models` array. If you need Copilot CLI, add the second section too.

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

A few things that are easy to get wrong:

- The `apiKey` line here is only an example. The line in your file is a secret reference that VS Code created, and it may be a long string starting `chat.lm.secret...`. **Don't replace it with the key itself, and don't share this line with anyone.**
- `maxInputTokens + maxOutputTokens` must not be more than the model's context size. Here `917504 + 131072 = 1,048,576`, which is exactly 1M. If you want more room for output, make the input smaller.
- `maxOutputTokens` is set to 128K here. It doesn't have to match the model's output limit; it just needs to be big enough. If you raise it, lower the input as well, so the total still fits.
- `vision` says what the model can do: Flash can read images, V4 Pro can't. Don't change Pro's `vision` to `true`.
- The second section is for the Copilot CLI agent host. Chat doesn't need it to choose a model, so if you only use Chat you can delete the whole section. If you keep it, `customendpoint/DeepSeek/deepseek-flash` must match the group name and the model `id` in the first section.
- The `none/low/high/max` values in `supportsReasoningEffort` come from the configuration that works today. After VS Code or DeepSeek updates, go by the options actually shown in the drop-down menu.

Save the file.

### 5. Choose a model and test it

1. Go back to Chat. If the model doesn't appear, press `⇧⌘P` and run `Developer: Reload Window`, then open the model picker again.
2. Choose **DeepSeek V4.1 Flash**.
3. Send a test, for example: "In three sentences, tell me which model you are and what you can do."
4. Paste in a picture **with no personal information in it** and ask "What's in this picture?" Check that Flash can see the picture.
5. Switch to **DeepSeek V4 Pro** and paste in the same picture. Pro can't read images, so check that it doesn't.
6. Open the [DeepSeek Platform](https://platform.deepseek.com/) and, on the usage page, check the tokens and balance for this test.

### 6. Effort levels and usage

1. In the model picker, click the `>` next to the model name to open **Thinking Effort**.
2. Choose `low` and send a question. Then choose `high` and send the same question. Compare how long the replies are, how quickly they came and how much usage each one took.
3. Go back to the platform and compare the tokens for the two requests. The higher the level, the more reasoning tokens it uses and the more it costs.

For model capabilities, prices and context sizes, go by [DeepSeek's models and pricing page](https://api-docs.deepseek.com/quick_start/pricing/). For what each VS Code field means, see [Language Models](https://code.visualstudio.com/docs/copilot/customization/language-models) and [Custom Endpoint](https://code.visualstudio.com/docs/agent-customization/model-providers).

### 7. Keep your key and settings private

- Keep `chatLanguageModels.json` on your Mac only. **Don't commit it to a repository**, and don't take a screenshot of it and send it to a group chat.
- The file holds a secret reference, not the key itself. Even so, keep the reference and your Mac's settings private.
- To share the configuration with someone, replace `apiKey` with an `${input:...}` placeholder, delete the second section (the Copilot CLI settings), and ask them to use their own key.
- Keep the real key out of chats, screenshots, the course repository and shared documents. If you reinstall, type it into VS Code again.

### 8. Troubleshooting

| What you see | Check this first |
|---|---|
| No DeepSeek in the model picker | Save the JSON file and run `Developer: Reload Window`. Check that `toolCalling: true` is set. If you use the Copilot harness, check that `chat.agentHost.byokModels.enabled` is turned on |
| 401 or 403 error | Whether the key is valid and you have enough balance. Don't paste the key into a chat to get help |
| 404 error | Whether `url` goes all the way to `/chat/completions`, and whether `apiType` is `chat-completions` |
| Pictures won't send | Whether the current model is Flash, and whether `vision` is `true` |
| No Thinking Effort option | Whether `thinking`, `supportsReasoningEffort` and `reasoningEffortFormat` are all there |
| Replies are slow or cost a lot | Switch back to Flash, lower the effort to low and shorten the context. Check the usage on the platform |

- [ ] VS Code is installed and Chat opens.
- [ ] The Language Models editor opens.
- [ ] You can see both DeepSeek models under the Custom Endpoint.
- [ ] Flash passes the text test and the picture test, and you've confirmed that V4 Pro can't read pictures.
- [ ] You can see the usage for this test on the platform.
- [ ] `chatLanguageModels.json` stays on your Mac only. You haven't committed it or taken a screenshot of it.
