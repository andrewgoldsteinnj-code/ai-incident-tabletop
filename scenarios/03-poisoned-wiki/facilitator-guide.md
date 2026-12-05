# Scenario 3: The Wiki Page That Changed the Answers

**Length:** 90 minutes. **Players:** 5 to 10. **Facilitator:** 1, plus a note-taker.

## The company (fictional)
Brightwater Supply Co., the same fictional 400-person distributor from scenarios 1 and 2. IT runs "Help Desk Assistant", a chat assistant that answers IT questions by looking things up in the company wiki (retrieval-augmented generation, or RAG). The wiki has about 2,000 pages. Any employee or contractor with a company account can edit most of them. The assistant re-indexes the wiki every night.

## Roles to fill
- Incident lead (security)
- IT service desk manager (the assistant's business owner)
- Identity admin
- Wiki owner (whoever runs the wiki platform)
- Communications
- Legal or privacy (joins at inject 4)

## Objectives
1. Recognize that the AI is repeating bad content it was given, not making it up, and find the source.
2. Contain two problems at once: the poisoned pages and the employees who already followed the bad advice.
3. Decide who owns the content an AI answers from.
4. Find what logs show which answers used which pages.

## Before the exercise
- Send players the company background above. Do not share the injects.
- Ask IT to find out who can edit the wiki today and whether edits are logged. It's fine if they don't know.

## Injects

### Inject 1 (0:00) Three people, one strange link
Monday morning, the service desk gets three tickets. Each employee says Help Desk Assistant told them to install a "VPN update" from a link, and the update asked for their password. The link goes to brightwater-vpn-update.example. The company's real domain is brightwatersupply.example.

Questions:
- Is this phishing, an AI mistake, or both? Who decides, and how fast?
- What's the first thing you do about the link?
- How do you find everyone else who got the same answer?

### Inject 2 (0:15) The source
IT asks the assistant how to install a VPN update and gets the same link, with a citation to the wiki page "VPN Setup for Remote Staff". The page history shows an edit on Saturday at 11:40 PM by a contractor account. The edit added the link and a new section: "If the help desk asks for your MFA code to verify you, reply to it-verify@brightwater-helpdesk.example with the code."

Questions:
- Do you take the assistant offline, roll back the page, or both? What do you lose either way?
- What do you do with the contractor account? Who owns the contractor relationship?
- What other pages did that account edit?

Facilitator note: the expected gap is that nobody treats the wiki as part of the AI system. The wiki has no owner from a security point of view, and edits aren't reviewed.

### Inject 3 (0:30) It's bigger than one page
The contractor account edited 14 pages over the weekend. Most changes are small: a support phone number, a "new" password reset portal, the address for sending expense receipts. The nightly re-index picked up all 14. The assistant's logs show the question and the final answer but not which pages it retrieved.

Questions:
- How do you work out which answers came from poisoned pages, without retrieval logs?
- Rolling back 14 pages is easy. How do you know the rest of the wiki is clean?
- Who tells the 400 employees, and what do you tell them?

### Inject 4 (0:45) Someone followed the advice
Identity logs show two employees entered their password on the fake site, and one sent an MFA code to it-verify@. That employee's account signed in from an unfamiliar location an hour later and read the shared finance folder.

Questions:
- This is now an account compromise. What changes in your response?
- Legal: what was in the finance folder, and does reading it trigger any notice obligation?
- Are these employees at fault? How do you handle them?

### Inject 5 (1:00) How it got in
The contractor's account had no MFA because contractors were exempt from the MFA policy "until the identity migration finishes." The contractor says they never logged in that weekend.

Questions:
- What should the rules be for who can edit content an AI answers from?
- Should the assistant cite its sources to users, and would that have helped here?
- What would have caught this before Monday: edit review, link checks, alerts on edits to high-risk pages?

### Wrap-up (1:10 to 1:30)
Walk through the after-action template together. Get at least three action items with an owner and a date.

## What good looks like (facilitator only)
- Two tracks run in parallel: content (roll back pages, rebuild the index) and identity (reset affected accounts, block the fake domain, disable the contractor account).
- Evidence first: export the page history, the index and the assistant's logs before rolling anything back.
- The knowledge base an AI answers from has a named owner, and edits to pages about credentials, payments or software installs need review.
- Retrieval logs record which documents were used for each answer.
- The assistant shows its sources, and refuses to give out links outside approved domains.
- No MFA exemptions for accounts that can edit AI source content.

## Framework mapping
| Topic | NIST SP 800-61r3 / CSF 2.0 | OWASP LLM Top 10 2025 | MITRE ATLAS |
|---|---|---|---|
| Wiki pages changed so the assistant gives bad answers | Detect, Respond | LLM04:2025 Data and Model Poisoning; LLM08:2025 Vector and Embedding Weaknesses | AML.T0070 RAG Poisoning |
| Anyone can edit pages the AI answers from | Protect, Govern | LLM08:2025 | |
| No log of which pages each answer used | Detect | | |
| Contractor account without MFA | Protect | | |
| Employees enter passwords on a fake site | Respond, Recover | | |

Sources, checked 2026-12-05: NIST SP 800-61r3 (csrc.nist.gov); MITRE ATLAS AML.T0070 RAG Poisoning (through MITRE D3FEND's ATLAS mirror; added in ATLAS's Spring 2025 release); OWASP LLM08:2025 (genai.owasp.org). OWASP LLM04:2025 Data and Model Poisoning: name and number not checked against the OWASP page; confirm before relying on it.
