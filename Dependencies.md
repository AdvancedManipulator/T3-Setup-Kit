# What you need and where to get it

[Start here](README.md) · [Example workspace](Structure.md)

The kit is a set of Markdown documents. You can read them in a text editor. To run the guided interview in T3, use the following checklist on the computer that will run the agent.

## First run

| Item | Where to get it | How to check |
| --- | --- | --- |
| T3 Code | [Desktop downloads](https://github.com/pingdotgg/t3code/releases) or [installation guide](https://t3.codes/docs/install) | Open the app and select a private test folder. If your organization already hosts T3, ask for access to its approved environment. |
| One supported agent and an account authorized to use it | Choose one option below. Confirm plan limits or charges before use. | Open a conversation and try the test below. A listed provider alone does not prove access. |
| The setup plan | Copy [T3-Implementation-Plan.md](T3-Implementation-Plan.md) from this kit. If you received a ZIP, extract it first. | Verify you can read the file in the test project. Keep personal answers outside the shared kit. |

### Choose one provider to begin

- [Codex setup](https://t3.codes/docs/providers-codex) — In T3 use the Welcome page or Settings → Providers to set up Codex. T3 can install the missing CLI and guide you through ChatGPT sign-in. [Manual CLI instructions](https://developers.openai.com/codex/cli).
- [Grok Build setup](https://t3.codes/docs/providers-grok) — In T3 open Settings → Providers → Grok Build and follow the sign-in instructions for your environment.
- Already using another approved provider? Check its requirements in the [T3 installation guide](https://t3.codes/docs/install). A second provider is optional.

Use the provider's own sign-in screen. Never paste passwords, tokens or account recovery details into the plan. If setup fails, check the selected environment, account and provider status before installing more software.

### Verify the setup before connecting data

> Read only T3-Implementation-Plan.md. Ask me the opening questions and stop. Do not create files, contact anyone, connect services or schedule work.

A successful trial asks relevant questions and waits. Try a fictional task from [Examples.md](Examples.md). If the assistant cannot see the file, attach it or paste its contents. The trial does not verify access to any other system.

## Optional dependencies by feature

Start with the first-run checklist. Add a tool only when a selected workflow needs it. These are examples, not a required software bundle.

| Desired capability | Where to get it | When to skip it |
| --- | --- | --- |
| Clone a repository or track revisions | [Git downloads](https://git-scm.com/downloads) or [GitHub Desktop](https://desktop.github.com/) | A local copy of the documents is enough. A private GitHub repository requires an invitation to access it. |
| Launch T3 with npx or run JavaScript helpers | [Node.js downloads](https://nodejs.org/en/download) | Desktop setup without a helper requiring Node.js. Follow the specific helper's version requirements. |
| Run custom automation | [Python](https://www.python.org/downloads/) or [PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) | This kit ships no scripts. Choose a runtime only after the implementation plan identifies one. |
| Read mail, calendars, meetings, or files | Your provider's connected apps or your organization's approved integrations. For ChatGPT see [Apps in ChatGPT](https://help.openai.com/en/articles/11487775-apps-in-chatgpt). | Use a fictional sample or an approved manual export. Confirm that the chosen agent can perform the exact operation. Finding a meeting does not establish transcript access. |
| Keep a personal knowledge base | An approved notes app or [Obsidian](https://obsidian.md/download) | A private text file is enough for a small workflow. |
| Run recurring work | Check the scheduling features available in your T3 environment or use an approved operating-system scheduler. | Start on demand. Before enabling a schedule, verify one trigger owner, time zone, a pause method and duplicate prevention. |
| Print a checklist | Existing operating-system print queue and the printer manufacturer's support site for the exact model | Keep digital output unless paper is requested. Verify a preview and confirm the destination first. |

## What the assistant should report

For each selected feature, name the dependency, why it is needed, where to obtain it, whether it was verified, and a fallback if unavailable. Separate missing software from missing permissions. Ask before installing software, changing configuration, authorizing access or adding costs. Do not treat a skipped optional tool as a setup failure.
