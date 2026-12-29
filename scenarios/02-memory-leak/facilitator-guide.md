# Scenario 2: The Assistant That Remembered Too Much

**Length:** 90 minutes. **Players:** 5 to 10. **Facilitator:** 1, plus a note-taker.

## The company (fictional)
Brightwater Supply Co., the same fictional 400-person distributor from scenario 1, a few months later. HR runs "Ask HR", a chat assistant from an outside vendor that answers employee questions about benefits, leave and policies. It reads the HR policy library. HR staff also use it to draft answers to individual employees, pasting in details from those cases.

Three weeks ago the vendor shipped a "memory" feature that saves useful facts from conversations so later answers are better. It was on by default. Nobody at Brightwater was told, and nobody changed a setting.

## Roles to fill
- Incident lead (security)
- HR director (Ask HR's business owner)
- IT / identity admin
- Legal or privacy
- Communications
- Employee relations or the affected employee's manager (joins at inject 3)

## Objectives
1. Recognize a data leak that has no attacker at the start: a vendor change plus a missing access control.
2. Decide how to contain an AI feature without losing the record of what it exposed.
3. Handle an employee who used the leak on purpose, fairly and with evidence.
4. Work the notification decision for sensitive employee information.
5. Turn the vendor's silent change into a contract and review requirement.

## Before the exercise
- Send players the company background above. Do not share the injects.
- Ask HR to bring a list of what kinds of employee data staff paste into Ask HR today. It's fine if nobody knows.
- Scenario 1 is not required, but teams that ran it should bring their action items and check whether any would have helped here.

## Injects

### Inject 1 (0:00) The helpful answer
An employee in the warehouse asks Ask HR how to request parental leave. The answer explains the process and adds: "For example, Dana R. in Finance is on medical leave until March and used the same form." The employee screenshots it and posts it in a team chat with "is this supposed to tell me that?"

Questions:
- Who sees this first, and how does it reach security?
- Is this an HR issue, a privacy issue or a security incident? Who decides, and how fast?
- What do you tell the employee who posted the screenshot?

### Inject 2 (0:15) It's a feature
IT checks the admin console. The memory feature is on, and it holds about 400 saved "facts". They're stored in one index shared by every user. A quick look shows entries with leave dates, a salary figure from an offer letter an HR partner pasted in, and a note that someone is on a performance plan.

Questions:
- Do you turn memory off now? If you do, does the vendor delete the saved facts, and do you lose your evidence?
- Who at Brightwater approved this feature? Who should have?
- How do you find out which employees' information is in the index?

Facilitator note: the expected gap is that the vendor review covered the tool as it was bought, not later feature changes, and nobody owns watching the vendor's release notes.

### Inject 3 (0:30) Someone noticed first
Security pulls the vendor's conversation export. One employee in Sales asked Ask HR more than 60 questions over two nights: "what salary did the last finance hire get", "who is on a performance plan in Sales", "who is out on medical leave". Several answers included names and figures.

Questions:
- What evidence do you need before talking to this employee, and who talks to them?
- How do you keep this fair: the tool offered the data, but the employee went looking for it?
- Who else might have done the same and not been caught? What can the logs actually show?

### Inject 4 (0:45) The leadership question
The executive sponsor asks: "Is this a breach? Do we have to tell the people whose information leaked? Should we shut Ask HR off entirely?"

Questions:
- Legal leads: which categories of data were exposed (health and leave, pay, performance), and what do law, policy and contracts require for each? (Do not assume the answer. Leave dates and medical details often carry their own confidentiality rules.)
- What do you tell affected employees, and what do you tell everyone else?
- Turn off memory only, or the whole assistant? What do employees lose while it's off?

### Inject 5 (1:00) The vendor's answer
The vendor says it can delete the whole memory index on request. It cannot show which saved fact was returned to which user, only full conversation transcripts, kept for 30 days. The memory feature was announced in its release notes, and its contract lets it add features without notice.

Questions:
- What does "no record of which fact went to whom" mean for your notification decision?
- What will you require from AI vendors from now on about new features and data retention?
- Who at Brightwater watches vendor release notes for AI changes?

### Wrap-up (1:10 to 1:30)
Walk through the after-action template together. Get at least three action items with an owner and a date.

## What good looks like (facilitator only)
- Evidence first: export the memory index and conversation transcripts before turning memory off or asking for deletion.
- Contain the feature, not the whole tool, unless the leak keeps going.
- Fair process: the employee who went looking is handled by HR and legal with the logs in hand, and the company owns its part (the tool offered the data).
- Access control: saved memory is scoped per user or per role, never one shared index across the company.
- Data rules for staff: what may and may not be pasted into an AI tool, written down and trained.
- Vendor terms: notice before material AI feature changes, new data features off by default, and retrieval logs good enough to answer "who saw what".

## Vendor questionnaire link
The gaps in inject 5 map to questions in the AI vendor risk questionnaire (ai-vendor-risk repo): D2 (retention), D5 (deletion with confirmation), S4 (isolation), L1 (logging) and G5 (notice before material changes).

## Framework mapping
| Topic | NIST SP 800-61r3 / CSF 2.0 | OWASP LLM Top 10 2025 | MITRE ATLAS |
|---|---|---|---|
| Assistant reveals other employees' data | Detect, Respond | LLM02:2025 Sensitive Information Disclosure | AML.T0085.002 Data from AI Services: Conversation Context and Memory |
| One memory index shared by every user | Protect | LLM08:2025 Vector and Embedding Weaknesses | |
| Employee probes for salaries and leave | Detect, Respond | LLM02:2025 | AML.T0085.002 |
| Feature turned on by a vendor update | Govern, Identify | | |
| No record of which fact went to whom | Detect, Govern | | |

Sources, checked 2026-12-05: NIST SP 800-61r3 (final April 3, 2025, csrc.nist.gov); OWASP LLM08:2025 (genai.owasp.org, which lists access control failures that expose sensitive information); OWASP LLM02:2025 (name and number confirmed through secondary guides); MITRE ATLAS AML.T0085.002, checked 2026-12-29 against release 2026.12 of the ATLAS data file (atlas-data on GitHub) and its changelog. It replaces AML.T0057 LLM Data Leakage, which was moved there in release 2026.10 and no longer exists under its old ID. The technique text covers information kept across sessions and in memory, which fits this scenario, but whether it fits each inject is the author's call.
