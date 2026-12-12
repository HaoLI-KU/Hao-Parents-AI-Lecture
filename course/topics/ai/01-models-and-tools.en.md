---
title: Two layers of AI, and Codex on your own account
summary: Tell the interface from the model, sign up for the DeepSeek Platform, create an API key, send a test and check the usage.
zh_hash: a6ce6601e2
---
### 1. Think of AI in two layers

1. **The interface is where you work.** You open Codex and type your task there.
2. **The model writes the answer.** On this Mac, Codex is connected to DeepSeek.
3. **The interface shows you the result.** Start with a simple question and see whether a reply comes back.
4. **Then check it yourself.** If you asked about a fact, compare the answer with the original source. If you asked how to do something, try one step yourself.

<figure>
  <img src="../../../assets/topics/ai/illustrations/ai-two-layers.svg"
       alt="Two stacked boxes. The top one is the computer interface, where you give the task. The bottom one is the model, which works on what you typed and writes the answer."
       width="840" height="330">
  <figcaption>Concept diagram, labelled in Chinese. The top box, "Codex · 界面" (interface), is where you type the task and read the answer. The bottom box, "DeepSeek · 模型" (model), works on the task and writes the answer. Below is how this Mac is connected.</figcaption>
  <div class="model-line"><span>Top layer · Codex interface</span><b aria-hidden="true">→</b><span>Bottom layer · DeepSeek model</span></div>
</figure>

For reference: in mainland China, use a DeepSeek chat service that's available there for everyday conversations. To check that Codex on your Mac is connected properly, send it a test request and then look at the usage in your DeepSeek account. [Countries where OpenAI services are available](https://help.openai.com/en/articles/7947663-chatgpt-supported-countries)

### 2. Get Codex working with your own DeepSeek account

Today you'll do the whole journey yourself. You start with your own account, get a reply in Codex, and then find the usage for that request on the platform.

1. **Sign in to the platform.** In your browser, open the [DeepSeek Platform](https://platform.deepseek.com/). Sign up or sign in with your own account, and complete any checks the page asks for. Open the balance and usage pages. Before you test, write down your balance and the time.
2. **Add a little credit.** Open the **Top up** page and check the amount and the account. If the page allows it, add about 10 yuan as a practice budget. After paying, go back to your account page and check the balance. Choose from the amounts the page actually offers. If none of them suits you, leave this step until you've talked it over with the family.
3. **Create an API key.** Under **API keys**, create a key just for this Mac. You could call it `my-codex`. Think of it as a key that lets this tool use your account. Pause any screen sharing before you create it. Save the key somewhere safe on your Mac as soon as it appears. Only put it into the connection settings on your Mac, never into a chat box, a screenshot or the course repository.
4. **Connect the new key to Codex.** Codex already works on this Mac. With a family member, look at how it currently connects to DeepSeek and where the key is stored. Keep a copy of the original settings so you can put them back if needed. Then swap in the new key you just created. For now, keep the model and connection address that already work. DeepSeek's official setup uses the Responses API, and its example keeps the key in a configuration file on your Mac, but this Mac may be set up differently, so check before you swap the key. Don't share the configuration file, and don't save a backup in the course folder. When you've finished, quit the desktop app completely, reopen Codex and check that it's using the DeepSeek settings. If the setup on your Mac isn't what you expected, compare it with [DeepSeek's official guide to Codex](https://api-docs.deepseek.com/quick_start/agent_integrations/codex/) before you decide whether to change anything.
5. **Send a short test.** Start a new conversation in Codex and type "Reply with just: Connected." When the reply arrives, write down the time you sent the message. If you see an authentication error, check the key and the current settings. If it says your balance is too low, check your balance on the platform. Fix the cause before you send another test.
6. **Check the usage on the platform.** Open the usage details and choose the day of your test. If the page lets you filter by API key, choose your new key and the test date. Work with whatever the page shows: the time, the model and however much detail it gives. If it only shows totals, compare the totals from before and after the test. Read the input tokens, output tokens and cost on the page. A token is a small unit of text that the model works with, so the number of tokens can differ from the number of words you see on screen. If the balance only shows a few decimal places, rely on the usage details instead. If no record has appeared yet, write down the test time and the key name, and check again later.

In this first lesson, the main aim is to get a test reply. If you haven't checked the usage yet, or you got stuck partway through signing up, paying or connecting, finish those steps before you set up Harness in Lesson 2.

### 3. Pick a tool for the job in hand

| What you want to do | Try this first | An everyday example |
|---|---|---|
| Ask how to do something while it watches your Mac screen | Voice call and screen sharing in the Mac app of Doubao (ByteDance's AI assistant) | "How do I take a quick look at a photo in Finder?" |
| Ask a question, get ideas or get a first draft of some text | In mainland China, start with whichever DeepSeek or Kimi chat service is available to you (Kimi is Moonshot AI's chat assistant) | "Turn these three things into a weekend reminder for the family." |
| Create or change actual files for a practice project | Codex | "Create a family menu web page in the practice folder that opens in a browser." |
| Hand several documents to a work assistant and get one finished piece back | Find out about ChatGPT Work and Kimi Work | "Sort a few made-up recipes into a table by category." In this first lesson, just learn what it's for. |

The table is organised by what you want to do. Some of these tools can do similar things, so in class we start with whichever is easiest to get going. Codex can also run tasks in the cloud. That's about where the work runs, which is a separate idea from a work assistant such as ChatGPT Work.

### Wrapping up

In one sentence, say which tool you opened and which model it uses behind the scenes. Then pick a situation from the table that you often come across, and say why you'd open that tool first. In Lesson 2 we'll set up DeepSeek Harness, and in Lesson 3 we'll compare reasoning effort levels, check usage, then practise reading a web page and your Mac's calendar.

For reference: [Codex official page](https://openai.com/codex/) · [OpenAI's prompting guide](https://learn.chatgpt.com/docs/prompting) · [Kimi Work official overview](https://www.kimi.com/en/help/kimi-work/overview) · [DeepSeek API docs](https://api-docs.deepseek.com/)

### Mum's checklist

You both follow the same lesson, but each of you uses your own account, key and sign-in.

1. Explain in your own words what the interface does and what the model does.
2. Sign up for or sign in to your own DeepSeek Platform account, and add a little credit, following the steps on the page.
3. Create your own API key and connect it to Codex on this Mac. Send a test, then check the usage on the platform. If this Mac doesn't have Codex yet, download and install it with a family member from the [Codex official page](https://openai.com/codex/).
4. Write down any step where you got stuck. We'll carry on with Harness in the next lesson.
