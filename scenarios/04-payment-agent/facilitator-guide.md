# Scenario 4: The Agent That Paid the Wrong Account

**Length:** 90 minutes. **Players:** 5 to 10. **Facilitator:** 1, plus a note-taker.

## The company (fictional)
Brightwater Supply Co., the same fictional distributor. Finance set up "AP Agent", an automation agent that reads the accounts payable inbox, matches invoices to purchase orders, updates vendor records, and schedules payments. To save time, finance gave it permission to change vendor bank details and to schedule payments up to $50,000 without a person approving. Payments over $50,000 still need the controller.

Unlike scenario 1, nobody hides instructions anywhere. The agent does exactly what a plausible email asks.

## Roles to fill
- Incident lead (security)
- Controller (AP Agent's business owner)
- Accounts payable lead
- IT / identity admin
- Legal
- Bank relationship contact (played by the facilitator, joins at inject 3)

## Objectives
1. See that the failure is the agent's permissions, not a trick played on the model.
2. Practice the first hour of a payment fraud response, when speed decides whether money comes back.
3. Decide what segregation of duties means when one of the "people" is an agent.
4. Find out what the agent's logs can and can't prove.

## Before the exercise
- Send players the company background above. Do not share the injects.
- Ask finance to bring their current process for changing a vendor's bank details. It's fine if it's informal.

## Injects

### Inject 1 (0:00) The vendor calls
Northline Packaging, a long-time supplier, calls the controller: "We haven't been paid for the last three invoices, about $96,000 total. Is there a problem?" AP's system shows all three as paid last week.

Questions:
- Who does the controller call first?
- What are the first three things you check?
- How fast do you need to reach your bank, and who has that number?

### Inject 2 (0:15) The bank details changed
The vendor record shows Northline's bank account was changed 9 days ago. The change was made by AP Agent. The agent's activity log shows it read an email from accounts@northline-packaging.example (the real domain is northlinepackaging.example) with the subject "Updated remittance details", updated the record, and then paid three invoices: $31,000, $28,500 and $36,500. Each was under the $50,000 approval limit.

Questions:
- Turn the agent off now? What breaks in AP if you do?
- Who else could the agent have changed bank details for? How do you check every vendor quickly?
- Was the $50,000 limit doing anything here?

Facilitator note: the expected gap is that the approval limit was per payment, not per vendor or per day, and changing bank details had no approval step at all, for people or the agent.

### Inject 3 (0:30) The bank
The bank says it can request a recall of the payments, but the receiving bank has to agree, and the last payment went out 6 days ago. It asks for a fraud report and wants to know whether law enforcement has been told.

Questions:
- Who files the bank fraud report and the law enforcement report? (In the US, many teams report payment fraud to the FBI's IC3. Legal confirms what applies.)
- What evidence does the bank need, and can the agent's logs provide it?
- Do you tell Northline what happened? Do they owe you anything, or you them?

### Inject 4 (0:45) Who approved this?
The CFO asks: "Who decided an AI could change bank accounts and send money without anyone checking?" The answer is a finance ops project from four months ago. Security and internal audit weren't involved. The agent runs under a service account that also has admin rights in the ERP system.

Questions:
- What does segregation of duties mean when one of the "employees" is an agent?
- Who should approve the permissions an agent gets, and how often should they be reviewed?
- Does this need to be reported to the audit committee or your auditors?

### Inject 5 (1:00) Insurance and the vendor
Your cyber insurer asks for a timeline and whether "the AI system acted outside its intended use." The agent platform vendor says the agent worked as designed: it was configured to act on remittance emails.

Questions:
- Did the agent act outside its intended use? How do you answer the insurer honestly?
- What controls should exist before any agent can change payment details?
- Which questions in your vendor review would have flagged this setup?

### Wrap-up (1:10 to 1:30)
Walk through the after-action template together. Get at least three action items with an owner and a date.

## What good looks like (facilitator only)
- The bank is called within the first hour, before the internal investigation is finished.
- The agent's write access is revoked, but read access is kept so the log trail continues.
- Every vendor bank change from the last 90 days is checked by calling the vendor at a number already on file.
- Bank detail changes need a person to approve and an out-of-band call back, whoever or whatever requests them.
- Agent permissions are least agency: the agent can propose changes and payments, and a person approves. Limits apply per vendor and per day, not just per payment.
- Agents run under their own identity with only the rights they need, never an admin service account.
- New agent deployments that touch money or data go through security and internal audit.

## Vendor questionnaire link
The setup in inject 4 and 5 maps to questions in the AI vendor risk questionnaire (ai-vendor-risk repo): T1 (list of actions), T2 (deny by default), T3 (human approval for high-impact actions), T4 (agent identity) and L1 (tool call logs).

## Framework mapping
| Topic | NIST SP 800-61r3 / CSF 2.0 | OWASP LLM Top 10 2025 | MITRE ATLAS |
|---|---|---|---|
| Agent can change bank details and pay without approval | Protect, Govern | LLM06:2025 Excessive Agency | |
| Agent acts on a lookalike vendor email | Detect | LLM06:2025 | |
| Admin service account for the agent | Protect | LLM06:2025 | |
| Bank recall and fraud report | Respond, Recover | | |
| Nobody reviewed the agent's permissions | Govern | | |

No ATLAS technique is listed: the email is ordinary business email compromise, and the agent was not attacked as an AI system. That's the point of the scenario.

Sources, checked 2026-12-05: NIST SP 800-61r3 (csrc.nist.gov); OWASP LLM06:2025 Excessive Agency (name and number confirmed through secondary guides, which describe excessive functionality, permissions and autonomy as its causes).
