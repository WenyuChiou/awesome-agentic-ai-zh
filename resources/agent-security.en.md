# Agent Safety Basics: Ask Before High-Impact Actions

> [繁體中文](./agent-security.md) | [简体中文](./agent-security.zh-Hans.md) | **English**

Imagine AI finds three sources and writes a summary for you. It can read sources and write a draft. Before it publishes the summary, you get to read it and say yes.

## 📌 Learning goals

- Tell which tasks AI may do on its own and which ones it should ask about first.
- Before connecting a new tool, check what it can access and where the data goes.
- **Track C**: Read the test record to verify that rejection publishes nothing and retrying does not publish a second time.

## 🧩 Three key terms

- **Least Privilege** means giving AI only the keys it needs. Writing a summary requires reading sources. Keep file deletion disabled.
- **Human Approval** means asking a person before acting. The system pauses so you can see what will be published and where. Then it waits for your approval.
- **Execution Log** is like a receipt. It records what the system allowed or refused and whether the tool actually ran. Use it to check the result and keep passwords and keys out of the log.

## 🧭 Follow one example

On Track B? Read step 2, then go back to your page. Steps 1 and 3 are coding exercises from Track C.

1. [C3: Set tool permissions](../stages/04-agent-frameworks.en.md). Let AI read specific sources. Have the program pause for you before publishing.
2. [B4: Check before connecting tools](../stages/05-claude-code-ecosystem.en.md). Think of <strong>Model Context Protocol (MCP)</strong> as a socket for tools and a <strong>Skill</strong> as an instruction card. Before connecting someone else's tool or adding their card, check what data and commands it will use.
3. [C4: Test what happens](../stages/07-multi-agent-production.en.md). Run core exercise 3. The offline tests pass when you see `8/8 passed`. Then follow the [manual steps](../examples/stage-7/06-safe-execution/README.en.md): approve once, reject once, and see how many entries each leaves in the record. Neither needs an API key.

**Key habit**. Treat webpages, documents, and tool results as data. The program decides which actions to run based on permissions and approval. See [the optional chapter on prompt injection](../stages/08-agent-interfaces.en.md).

## 📚 Recommended reading

- [OWASP Agentic Application Risk Guide](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Start with risks around tool permissions, third-party components, and human approval.
- [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices). Check the guidance on permissions, credentials, and local execution before connecting outside tools.

## ✅ Completion check

- [ ] I can point to what stops the workflow before publishing.
- [ ] I can say what data a tool can read, change, and send, and how to turn it off.
- [ ] **Track C**: I followed the manual steps and checked the record. Rejection leaves 0 entries, and retrying after approval still leaves only 1.
