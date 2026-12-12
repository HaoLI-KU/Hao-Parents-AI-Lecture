---
title: Set up Seedream and dsh-image-gen
summary: Sign up for Volcano Engine Ark, install dsh-image-gen, set up the provider and generate a test image.
zh_hash: 027f6a9c62
---
This lesson does one job: it sets up image generation in DeepSeek Harness, then makes one simple test image to show that it really works. The living-room design and image editing come in the next lesson.

The public lesson pages only use made-up content and sample text. Real family photos, house numbers, delivery labels and family belongings stay on your Mac.

### 1. Four names to tell apart

| Name | What it is | How this lesson uses it |
|---|---|---|
| **Seedream / SeeDream** | An image model from ByteDance's Seed team. It can make an image from text, make a new image from a reference picture, edit part of an image and produce a set of images | The model this lesson calls |
| **Jimeng AI (即梦)** | ByteDance's consumer image website and app, which runs on Seedream. Its membership is a consumer subscription | Fine to play with on your own, but it **can't** be used as the API for the DSH plugin |
| **Volcano Engine Ark (火山方舟)** | Volcano Engine's model API platform, run by ByteDance. You switch models on, create API keys and pay for what you use | The route this lesson uses (required) |
| **dsh-image-gen** | An image-generation plugin for DeepSeek Harness that supports the Seedream / Volcano Engine Ark provider | The plugin you install and set up in this lesson |

**About subscriptions**: a Jimeng membership and the Volcano Engine Ark API are billed separately. The DSH plugin needs an Ark API key and is charged per image, so you don't need to buy a Jimeng membership first. Volcano Engine also sells an Agent Plan, a different subscription that may include some Seedream Lite allowance. Before relying on it, check that it gives you an API key that works with `/api/v3`, and don't treat it as image credit. Only think about a Jimeng membership if you just want to make the odd image on the website.

### 2. Sign up for Volcano Engine Ark and switch on Seedream

1. Open the [Volcano Engine Ark console](https://console.volcengine.com/ark/region:cn-beijing) (in Chinese) and sign in with your own Volcano Engine account. Follow the on-screen steps for real-name verification and activation.
2. Find **Seedream** in the model marketplace or under 开通管理 (activation management), and switch on the version you want. In class, start with **Seedream 5.0 Lite** or **5.0 Pro**. Once the process works, move on to 5.5 or higher resolutions.
3. Open [API Key management](https://console.volcengine.com/ark/region:cn-beijing/apiKey) (in Chinese) and create a key just for this Mac, with a name such as `dsh-image-gen-dad` or `dsh-image-gen-mom`. Stop screen sharing first, and copy the key yourself. Never put the key in a chat, a screenshot or the course repository.
4. Go back to the console and check the billing method and your balance. The API is pay-as-you-go, and you're billed afterwards. Set aside a small amount of your budget for practice, and turn on usage or balance alerts.
5. Note down the region and the endpoint. The default endpoint for image generation is `https://ark.cn-beijing.volces.com/api/v3`. Go by what the console shows and what the plugin finds when it fetches models.

Common model IDs at the moment (go by what the console or the plugin shows):

- `doubao-seedream-5-5-261028`: Seedream 5.5, released on 9 November 2026, with API access opening up gradually.
- `doubao-seedream-5-0-pro-260628`: Seedream 5.0 Pro, one of the plugin's current defaults.
- `doubao-seedream-5-0-260128` / `doubao-seedream-5-0-lite-260128`: Seedream 5.0 Lite.

Example prices (official figures checked on 15 November 2026; the order page has the final word): Seedream 5.0 Pro costs about 0.3 yuan per image for outputs up to 2.36 megapixels, and about 0.6 yuan per image for anything larger. Seedream 5.5 costs about 0.28 yuan to edit a 2K square image. Lite is cheaper. Try out the composition with Lite at 1K, and switch to Pro or 5.5 at 2K once you're happy with it.

### 3. Install and turn on dsh-image-gen

1. In DeepSeek Harness, open the **Plugins** panel on the left. Go to **Installed** or the plugin marketplace and search for `dsh-image-gen`.
2. Install or turn it on, then restart Harness. The plugin's details page should now show an **Image Generation** settings form, and an image button appears next to the message box.
3. The plugin's README has a `--profile web` command. Don't copy it for the Desktop app; installing through the interface is all you need. If you can't find the plugin in the interface, check your Harness version first. Then ask a family member to help you install it from plugin management.
4. You only install it once. After a plugin update, open the details page again and check that the provider and model are still there.

### 4. Set up the Seedream provider

On the plugin's details page:

1. For the default provider, choose **ByteDance Seedream / 火山方舟** (Volcano Engine Ark). The interface may show 字节 Seedream (ByteDance Seedream) instead.
2. Paste in the API key you created in step 2.
3. Leave the endpoint (Base URL) as it is. If it's empty, enter `https://ark.cn-beijing.volces.com/api/v3`.
4. For the model, enter `doubao-seedream-5-0-pro-260628` to start with, or click **Fetch models** (拉取模型) and choose an available 5.5 or 5.0 Lite model.
5. Click **Test connection** (测试连接). When it passes, click **Fetch models** to check the model list. If it fails, see the troubleshooting table in step 6.
6. Set the output format (PNG or JPEG), the watermark switch and the workspace where images are saved. Whether you can turn the watermark off depends on the model and its terms; in class, keep the default.
7. After saving, go back to the message box in your conversation and check that the provider is Seedream, not the ChatGPT subscription option.

The key is stored only in DSH's credentials on your Mac. Don't put it in a lesson page, the repository, a chat or a screenshot just because it would be handy.

### 5. Generate a test image

Once it's set up, don't jump straight to the living room. Check that everything works with the simplest possible image: a red apple on white paper, with no text and nothing busy in the background.

```text
Please generate a minimalist product photo: one red apple on plain white paper, soft natural light, seen from the front and slightly above, 1:1 square. No text, no brands and no other objects.
```

When the image appears, check three things: the request didn't give an error, the image opens from the gallery or the workspace, and you can say which model it used and roughly what it cost. This test image is only for checking the setup. It doesn't go on the course website.

### 6. Costs, privacy and troubleshooting

**Costs**

- You pay per image. Try the composition with Lite at 1K first, then use Pro or 5.5 at 2K for the final image.
- Check usage, balance and bills in the Volcano Engine Ark console. Set a budget alert so you don't generate too many images in one go.
- Seedream 5.0 Pro costs about 0.3 yuan per image up to 2.36 megapixels and about 0.6 yuan for larger sizes. Seedream 5.5 costs about 0.28 yuan per 2K edit. The console has the final word.

**Privacy**

- Never put the API key in a screenshot, a chat or the repository. Keep it only in DSH's credentials on your Mac.
- Don't upload real family photos to the public repository. Handle images according to Volcano Engine Ark's terms.
- If your screen is being shown in class, stop sharing before you paste the key.

**Troubleshooting**

| What you see | Check first |
|---|---|
| 401/403 | Was the whole key copied? Is the model switched on? Is there an unpaid bill on the account? Do your real-name verification and region match? |
| 404, model not found | Is the model ID out of date? Click **Fetch models** and pick a current ID. Has 5.5 been opened to your account yet? |
| 429 | You've hit the rate limit. Wait a little, and send fewer requests at once or smaller batches. |
| Test connection fails | Does the endpoint end in `/api/v3`? Does the key belong to this region? Can your network reach Volcano Engine Ark? |
| It says it worked, but you can't see the image | Where do the gallery and workspace save images? Is the right provider selected? Refresh, or close and reopen the plugin. |
| Small text in the image (especially Chinese) comes out garbled | Ask for less text in the picture. Add any important text afterwards rather than relying on the model to write small text. |
| An edit changes too much | Write "Only change …, keep …" in the prompt, and mark the area with a selection. Ask for fewer changes at a time. |

### 7. Checklist

- [ ] You can say straight away that Seedream (also written SeeDream) is the official model name.
- [ ] Seedream is switched on in your Volcano Engine Ark account, and the API key is stored only on your Mac.
- [ ] dsh-image-gen is installed and turned on, with ByteDance Seedream / 火山方舟 as the provider.
- [ ] **Test connection** passes, and **Fetch models** shows the available models.
- [ ] You've generated a simple test image and can say which model, what size and roughly what it cost.
- [ ] You know what must stay private: the key, real photos and billing records.

#### For reference

- [Seedream 5.5 guide](https://docs.volcengine.com/docs/ark/seedream-5-5?lang=zh) (in Chinese)
- [Seedream 5.0 Pro guide](https://docs.volcengine.com/docs/ark/seedream-5-0-pro?lang=zh) (in Chinese)
- [Image generation guide](https://docs.volcengine.com/docs/ark/image-generation-tutorial?lang=zh) (in Chinese)
- [Model pricing](https://docs.volcengine.com/docs/ark/model-pricing?lang=zh) (in Chinese)
- [API Key management](https://console.volcengine.com/ark/region:cn-beijing/apiKey) (in Chinese)
- [dsh-image-gen plugin](https://github.com/shanliuling/dsh-image-gen/blob/main/README.en.md)
