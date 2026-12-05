# Runbook: Suspected AI Agent Compromise

Use when an AI agent or LLM app takes an action nobody asked for, leaks data, or follows instructions from content it read.

## 0. Before an incident (do this now)
- Inventory: every agent, its business owner, its tools, the credentials it uses and where its logs go.
- Kill switch: a documented way to revoke each agent's credentials and disable its tools, and at least two people who can do it, one of them in security.
- Logging: agent identity, tool, arguments, decision and time for every tool call, kept at least as long as your other security logs.

## 1. Triage (first 15 minutes)
- [ ] Record who reported it, when, and what they saw.
- [ ] Identify the agent, its owner, and the tools it can use.
- [ ] Ask: did the agent send data out, change records, or spend money? If yes, treat as high severity.
- [ ] Open an incident ticket and name an incident lead.

## 2. Preserve evidence (before or during containment)
- [ ] Export the agent's configuration: system prompt, tool list, permissions, model version.
- [ ] Export activity history: prompts, retrieved documents, saved memory, tool calls and outputs.
- [ ] Copy any files the agent read just before the event. Do not open them in another AI tool.
- [ ] Ask the vendor for logs they hold, and note their retention period.

## 3. Contain
- [ ] Revoke or rotate the agent's credentials (API keys, OAuth tokens, service accounts).
- [ ] Disable the tools that were misused (email, file write, publish, payments).
- [ ] Quarantine the source content (file, web page, ticket, email) so no other agent reads it.
- [ ] If the agent has memory or a shared index, export it first, then turn off memory writes. Ask the vendor to delete saved data only after legal agrees.
- [ ] Check other agents and users that could have read the same content.

## 4. Investigate
- [ ] Build a timeline: content arrives, agent reads it, tool calls, data leaves.
- [ ] Find the entry point: direct prompt, poisoned document, RAG source, tool output, or stolen credentials.
- [ ] List data exposed and recipients. Hand to legal or privacy for the notification decision.

## 5. Recover
- [ ] Fix the cause before turning the agent back on: narrow its tools, add human approval for sending or publishing, separate untrusted reading from acting.
- [ ] Re-enable with new credentials and watch closely for a set period.

## 6. Lessons learned
- [ ] Hold the review within 2 weeks. Use templates/after-action-report.md.
- [ ] Update the agent inventory, this runbook and vendor requirements.
