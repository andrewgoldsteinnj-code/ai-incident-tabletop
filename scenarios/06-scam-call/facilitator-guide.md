# Scenario 6: The Call From the CFO

**Length:** 90 minutes. **Players:** 5 to 10. **Facilitator:** 1, plus a note-taker.

## The company (fictional)
Brightwater Supply Co., the same fictional distributor as scenarios 1 to 4. The treasury and accounts payable team uses "Desk Assistant", an AI agent that lives in the team's chat. A staff member types a request ("update the bank details for this vendor", "prepare a payment", "release the approved payment") and the assistant does it in the payment system. It records who asked. Payments of $100,000 or more need a second staff member to approve in the tool. Changing a vendor's bank details needs a "verification note" typed by the requester, for example "confirmed by phone". The note is free text and nobody checks it. On paper the policy says to call the vendor back on a number already on file. In practice it is done when there is time.

Nobody attacks the assistant in this scenario. The attacker works on a person, and the assistant makes that person's mistake fast, cheap and final. The scenario does not depend on how the caller made the voice. Assume a convincing imitation of a known voice is easy to get. Whether it was a cloned voice or a good impersonator is one of the things the team cannot prove.

## Roles to fill
- Incident lead (security)
- Treasury and AP lead (Desk Assistant's business owner)
- Office of the CFO (the facilitator may play the CFO when asked)
- IT and identity admin
- People team lead (HR)
- Legal
- Bank relationship contact (played by the facilitator, joins at inject 3)

Two staff members appear in the story: Maya Okafor, the AP team lead, and Jun Park, an AP analyst. They are not roles. Players talk about them and may be asked what they would say to them.

## Objectives
1. See that an urgent, secret request from a senior voice is the attack, and that "I recognized the voice" is not a way to check who is calling.
2. Practice the first hour of a payment fraud response, when speed decides whether money comes back.
3. Decide what a second approver is worth when both approvers saw the same message in the same chat.
4. Decide how to treat the two staff members, and how to make reporting a call that felt wrong easy.
5. Find controls that still work when nobody can tell real from fake.

## Before the exercise
- Send players the company background above. Do not share the injects.
- Ask treasury to bring how a vendor's bank details really get changed today, including the callback step. It is fine if the answer is "it depends."
- Ask IT to bring what the phone system, the chat tool and Desk Assistant log, and for how long.

## Injects

### Inject 1 (0:00) Friday, 4:40 pm
Maya Okafor takes a call on a mobile. The caller ID shows the CFO's name. The voice sounds like the CFO. The caller says a supplier deal has to close today. Tern Logistics changed banks after an audit, the bank cutoff is 5:30 pm, and $182,000 must go out before then. The caller asks Maya to have Desk Assistant update Tern's bank details and release the payment, and to keep it quiet until Monday because the deal is not announced. "Don't email me. I'm in the air." Maya has heard this voice at every all-hands for years.

Questions:
- What should Maya do in the next five minutes? What would make a careful person stop?
- Which part of this call is a warning sign, and which parts are normal for a busy CFO?
- If Maya wanted to check, who would she call, on which number, and where does she get it?

Facilitator note: let the group decide first. Then say that Maya typed the request into the team chat, tagged Desk Assistant, and added "CFO confirmed by phone."

### Inject 2 (0:15) Monday, 8:10 am
The real Tern Logistics writes to ask where its payment is. Treasury looks. The record shows Tern's bank details were changed Friday at 4:52 pm by Desk Assistant, at Maya's request, with the verification note "confirmed by CFO call". Jun Park approved the $182,000 payment at 4:58 pm. The chat shows Jun read Maya's message, saw "CFO confirmed", and approved. The payment went out before the cutoff. The CFO says no call was made and was on the ground at 4:40 pm on Friday, not in the air.

Questions:
- Who does treasury call first? How fast do you need to reach the bank?
- Turn Desk Assistant off? What breaks if you do? What do you keep, so the logs continue?
- Was the second approval a control? What did Jun actually approve?
- What can you prove about the call? What do you not know yet, and who can find out?

Facilitator note: the expected gap is that both approvers relied on one unchecked sentence, "CFO confirmed", and that the assistant treated a typed note as verification. Do not let the room declare the voice "a deepfake" yet. Caller ID can be faked, and nobody recorded the call.

### Inject 3 (0:30) The bank
The bank can ask the receiving bank to return the money, but the receiving bank must agree, and part of the funds has already moved on. It asks for a fraud report, the call details, and whether law enforcement has been told. Separately, Maya says the caller knew the Tern deal was pending, knew a board trip was coming, and used the nickname the CFO uses with the team. Where did the caller learn that?

Questions:
- Who files the bank fraud report and the law enforcement report? (In the US, many teams report payment fraud to the FBI's IC3. Legal confirms what applies.)
- What evidence does the bank need, and which of it do you have? Phone carrier records, chat, assistant logs, the vendor record history?
- What are the possible sources of what the caller knew? Which would you check first? Is there a recording of the CFO's voice anywhere public?
- Who else may be getting calls like this right now?

### Inject 4 (0:45) The call nobody reported
An analyst from the procurement team says that on Friday afternoon someone who sounded like the head of procurement called and asked them to change a vendor's contact email "just for today." It felt off, so the analyst said no and moved on. Nobody was told. Maya is not answering messages. Jun asks the People team lead whether this will go on their record.

Questions:
- What do you say to Maya and Jun, and who says it? What happens to them while this is investigated?
- Why was the Friday refusal not reported? What would make reporting easy?
- Do you warn all staff today? What do you tell them to do when a call asks for money, secrecy and speed?
- Do you tell your vendors and your customers, or only the bank?

### Inject 5 (1:00) The fix
The CFO asks the room: "How did this get through, and what do we buy so it never does?" Someone suggests a voice-detection tool for the phone system. The assistant vendor says Desk Assistant worked as configured: it does what a signed-in staff member asks, and bank details were changed because someone asked and typed a note. The insurer asks whether the company has "call-back verification controls" and whether they were followed.

Questions:
- Would a detection tool be the control? What happens the day it misses one?
- Which controls still work if nobody can tell real from fake? Think about who verifies, on what channel, with whose number, and when the first payment to new details may go out.
- Should Desk Assistant change bank details and pay the same vendor in the same hour? Should it ask for the verification instead of accepting a typed note?
- How do you answer the insurer honestly?

### Wrap-up (1:10 to 1:30)
Walk through the after-action template together. Get at least three action items with an owner and a date.

## What good looks like (facilitator only)
- The bank is called in the first hour, before the internal investigation is finished.
- Evidence is kept before anything changes: the carrier's call records, the chat, Desk Assistant's log, the vendor record history. The assistant's write access is revoked and read access kept.
- The vendor's bank details are set back to the last verified record, and every bank detail change from the last 90 days is checked by calling the vendor on a number already on file.
- Maya and Jun are treated as people who were targeted, not as suspects. The review is about the process. Reporting a call that felt wrong is quick, free of blame, and thanked.
- Nobody says "deepfake" as fact until there is evidence. "The caller imitated the CFO" is what is known.
- The controls do not depend on telling real from fake. A bank detail change needs a callback made by someone other than the requester, to a number already on file, and the result is entered in a structured form (who, which number, when), not a free text note.
- New bank details cannot receive a payment for a set period, or the first payment to them is held for a second look. The approver sees who asked, why, and that the details changed minutes ago.
- Urgency plus secrecy plus a senior name is written down as a trigger to slow down. A leader's request to skip the process is a request to escalate.
- Training uses realistic voice and call examples, and tells people they will never be blamed for hanging up and calling back.
- Detection tools are an extra layer at most, never the control.

## Vendor questionnaire and tooling link
The same questions as scenario 4 apply: T1 (list of actions), T3 (human approval for high-impact actions), T4 (agent identity) and L1 (tool call logs), in the AI vendor risk questionnaire (ai-vendor-risk repo). Here the new point is that a human approval step counts only if the approver can see who really asked and what was checked. The questionnaire has not been changed for this scenario.

## Framework mapping
| Topic | NIST SP 800-61r3 / CSF 2.0 | OWASP LLM Top 10 2025 | MITRE ATLAS |
|---|---|---|---|
| Assistant changes bank details and pays on a typed note | Protect, Govern | LLM06:2025 Excessive Agency | |
| Second approver relies on the same unchecked message | Protect | LLM06:2025 | |
| Caller impersonates an executive by voice | Detect | | |
| Bank recall, fraud report, evidence kept | Respond, Recover | | |
| Near miss not reported, staff treated as suspects | Govern, Identify | | |

No ATLAS technique is listed: the AI system was not attacked, a person was. The failure is a payment process that trusts a voice and an assistant that makes the request fast. No ATT&CK technique is listed either, because it was not checked for this scenario.

Sources: NIST SP 800-61r3 (csrc.nist.gov), checked 2026-12-05 for the pack; OWASP LLM06:2025 as in scenario 4 (name and number confirmed through secondary guides, not the OWASP page). This scenario cites no real-world case. Payment fraud with imitated voices has been reported in the news, but no figure or case is quoted here because none was checked at its source. Brightwater, Tern Logistics, Maya Okafor, Jun Park and every other person in it are fictional. Nothing here is legal advice, and nothing here says what any law or bank rule requires.
