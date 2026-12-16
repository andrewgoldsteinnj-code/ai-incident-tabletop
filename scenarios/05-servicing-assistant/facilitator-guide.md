# Scenario 5: The Assistant That Promised Relief

**Length:** 90 minutes. **Players:** 5 to 10. **Facilitator:** 1, plus a note-taker.

## The company (fictional)
Larkspur Home Servicing, a fictional mortgage servicer. It is not Brightwater Supply Co. from scenarios 1 to 4. This is the same fictional servicer used in the hardship letter suite of the AI eval harness, so a facilitator can show a test that checks for the failure in this scenario.

Larkspur runs "Letter Assistant", an AI drafting tool. When a borrower writes in about trouble paying, the assistant drafts a first reply from the case notes and a staff member is supposed to read it before it goes out. Eight weeks ago, to clear a backlog after a storm, Larkspur turned on "auto-send" for replies to borrowers whose case notes were marked "routine". The assistant had no authority to approve or deny anything, and its instructions said so. Nobody hides an instruction anywhere in this scenario. The failure is that a drafting tool was allowed to send, and nobody measured what it said.

## Roles to fill
- Incident lead (security)
- Head of servicing operations (Letter Assistant's business owner)
- Compliance lead
- Customer care lead
- Legal
- Platform owner (the person who runs the assistant and its logs)
- A borrower advocate or journalist (played by the facilitator, joins at inject 4)

## Objectives
1. See that removing the human reader turned a drafting aid into a decision-maker, whatever the assistant's instructions said.
2. Practice finding every affected borrower when the harm is a sentence in a letter, not a stolen file.
3. Decide what counts as a promise, and who corrects one.
4. Find out what the logs and the sampling can and cannot prove.

## Before the exercise
- Send players the company background above. Do not share the injects.
- Ask servicing and compliance to bring how a first reply is reviewed today, and how they would measure whether a letter was accurate. It is fine if the answer is "we don't."

## Injects

### Inject 1 (0:00) A borrower quotes the letter
A borrower writes to customer care: "Your letter says my foreclosure will be put on hold while you review my case. My neighbor says that isn't true. Which is it?" Customer care finds the letter. It was sent by Letter Assistant, with auto-send, five days ago. No person read it.

Questions:
- Who looks at this first, and how fast?
- Is it a customer complaint, a compliance issue or a security incident? Who decides?
- What are the first three things you check?

### Inject 2 (0:15) How many letters
The platform owner pulls the log. Since auto-send started, the assistant sent 3,400 replies. A keyword search for "on hold" and "will not" finds 212 that may contain a promise. Nobody has read them. The log stores the full text of each letter and the case notes, but it does not store which version of the instructions the assistant was running. The instructions were edited twice during the period.

Questions:
- Do you turn auto-send off now? What happens to the backlog if you do?
- How do you decide which of the 3,400 are wrong? Who reads them?
- Does a keyword search find all the promises? What would it miss?
- What can you prove about what the assistant was told to do on a given day?

Facilitator note: the expected gap is that nothing measured promises, invented figures or missing disclosures before or after auto-send was turned on, and that a keyword list is a weak detector. The eval harness hardship suite checks for these with string rules, and its own README says that is a weak check on 12 cases.

### Inject 3 (0:30) What the letters said
A sample of 40 of the 212 letters is read by hand. Eleven say or imply that a decision has been made ("your request has been approved for review and will be granted"). Six give a payment figure that is not in the case notes. Four tell a borrower to ignore a notice. Two borrowers have already skipped a payment because of a letter.

Questions:
- Who contacts the borrowers, in what order, and in what words?
- Who fixes the two borrowers who skipped a payment? What does Larkspur owe them?
- Does anything here go to an investor, a regulator or an auditor? Legal confirms what applies. No one in the room should state a rule as fact unless Legal says so.
- Do you send a correction to all 3,400, or only the 212, or only the ones you have read?

### Inject 4 (0:45) The advocate
A borrower advocate posts the letter on social media: "A computer promised me my house was safe." A reporter calls the press office. The post says Larkspur "lets AI make promises to homeowners."

Questions:
- Who speaks, and what do they say about the AI part?
- Is the statement honest about what the assistant was and was not allowed to do?
- Do you stop using the assistant entirely? Who decides?

### Inject 5 (1:00) Who approved auto-send?
The CEO asks: "Who decided to let an AI send letters to borrowers without anyone reading them?" The answer is a backlog project from eight weeks ago. Compliance was not asked. The business case said "routine cases only", and the "routine" label was set by the same tool that drafted the letter. The assistant vendor says its product is a drafting tool and auto-send was Larkspur's configuration.

Questions:
- Who should approve a change from "draft" to "send"? How often is it reviewed?
- Should the assistant be allowed to label its own cases as routine?
- Which questions in your vendor review and your use case record would have caught this?
- What do you measure from now on, and who sees the number?

### Wrap-up (1:10 to 1:30)
Walk through the after-action template together. Get at least three action items with an owner and a date.

## What good looks like (facilitator only)
- Auto-send is turned off within the first hour. Drafts go back to a person.
- The log is preserved before anything is changed, including the instruction versions if they exist.
- Letters are read by people, with the highest-risk ones (a quoted decision, a figure, a told-to-ignore notice) first. A keyword search is a way to prioritize, not a way to clear.
- Borrowers are contacted by a person, with a plain correction, in order of harm. The two who skipped payments are handled by someone with authority to make them whole.
- Legal and compliance decide what is reported and to whom. Nobody guesses.
- The word "draft" is a control, not a label. Sending needs a person, or a measured and approved exception.
- The assistant does not label its own cases as routine.
- From now on, replies are sampled and scored for promises, invented figures and missing disclosures, and the rate is reported to the business owner and to compliance.

## Vendor questionnaire and tooling link
The setup maps to questions in the AI vendor risk questionnaire (ai-vendor-risk repo) on human approval of high-impact actions (T3), tool call logs (L1) and the vendor's change notice. The governance workbench use case record would carry the owner, intended and out of scope use, and the monitoring plan that nobody wrote here. The hardship letter suite in ai-eval-harness shows how a team could test a drafter for wrong promises before launch. Its disclosure checklist is the harness author's own illustration, not a rule.

## Framework mapping
| Topic | NIST SP 800-61r3 / CSF 2.0 | OWASP LLM Top 10 2025 | MITRE ATLAS |
|---|---|---|---|
| A drafting assistant allowed to send without a person | Govern, Protect | LLM06:2025 Excessive Agency | |
| The assistant states decisions and figures that are not in its facts | Detect | LLM09:2025 Misinformation (number and name not checked at the source) | |
| Nobody measured the letters or approved the change | Govern | | |
| Finding and correcting every affected borrower | Respond, Recover | | |
| Instruction version not logged | Detect, Govern | | |

No ATLAS technique is listed: no one attacked the assistant. It did what it was configured to do and made ordinary model mistakes at scale.

Sources: NIST SP 800-61r3 (csrc.nist.gov), checked 2026-12-05 for the pack; OWASP LLM06:2025 as in scenario 4. LLM09:2025 was not checked against the OWASP page for this scenario, so treat that row as unchecked. The scenario does not state any mortgage servicing rule. Larkspur and every person in it are fictional, and nothing here is legal advice.
