# Audit your own project

> **How you'll submit this lab**
>
> This repo is your lab. Fork it, do the work described below in your fork, then open a pull
> request back into this repository. An AI reviewer will check your PR against `rubric.md` and
> leave feedback directly on the PR. See `README.md` for the full workflow.

In this lab, you apply EU AI Act compliance thinking to work you actually built. Instead of a hypothetical scenario, the subject is your own Project 3 — the AI system you designed and built earlier in the course.

This is harder than auditing a fictional case. You know the system well, which means you have blind spots. You made design choices that felt reasonable at the time, and now you have to hold them up to a regulatory lens.

## Core path

1. Complete **CFU checkpoints**.
2. Complete **1. Recognize**.
3. Complete **2. Map roles**.
4. Complete **3. Identify obligations**.
5. Complete **4. Gap analysis**.
6. Complete **5. Remediation**.
7. Complete **Core**.
8. Complete **Phase 1: Write the system brief**.

> **Work requirement:** The tips provide guidance and partial templates. They do not provide the complete solution. You must do the work, run the checks, and explain your own result.

## Lesson alignment

- **Learning objectives:** By the end, you can produce a first-pass EU AI Act compliance assessment of a real AI system you built, identify the gaps between your design choices and the Act's requirements, and propose concrete remediation steps.
- **Lesson setup requirements:** Review the risk tiers (Article 5 prohibited, Annex III high-risk, Article 50 limited risk, minimal risk), the provider/deployer distinction, and the list of high-risk obligations from `01_eu-ai-act-fundamentals.md`.

---

## Submission hygiene

- **Filenames:** Use clear, descriptive names (avoid vague names such as `audit.md` or `compliance_final_v3.pdf`).
- **Scope:** Your **GitHub** repository must contain **only materials for this lab**—no unrelated projects, dumps, or personal files.
- **README:** Add a short file map if you submit multiple documents.

**GitHub only:** Submit the URL to a **GitHub repository** that contains everything for this lab. Do **not** submit a standalone Google Doc, Notion page, or cloud-only link.

---

## Kick-off

Before you can audit a system, you need to describe it precisely. Vague descriptions produce vague audits.

Pull up your Project 3. Your first task is to write a **system brief** — a one-page description of what you actually built, written as if you were handing it to an external reviewer who has never seen it before.

Your system brief must answer:

- What does the system do? (In plain language — no buzzwords)
- What inputs does it take? (Data types, sources, whether any of it is personal data)
- What does it output? (A score, a decision, a recommendation, generated text, a flag, a notification?)
- Who is affected by the output? (Employees, customers, applicants, members of the public?)
- Does a human review the output before any action is taken? If yes, what does that review look like in practice?
- Who built it? (You, a team, a third-party tool you configured?)
- Who would use it in production? (Your client, their staff, end users?)

Write this brief now. It becomes the foundation for every step that follows. Do not skip or shortcut it — a vague brief produces a vague audit.

---

## CFU checkpoints

### 1. Recognize

Read your own system brief and assign a first-pass risk tier: prohibited, high-risk, limited risk / transparency, or minimal risk. Write one paragraph justifying your classification by reference to the specific Article 5 category, Annex III area, or Article 50 obligation that applies. If you believe the system is minimal risk, justify that too — "nothing applies" is a conclusion that requires evidence, not just a default.

### 2. Map roles

Identify your role, your client's role, and any third-party vendor's role in the AI Act's terms. Use the provider/deployer/importer framework.

- If you delivered a custom-built system: you are likely a **provider** for the purposes of this exercise.
- If you configured or integrated a third-party AI tool: you helped a **deployer**.
- If both: map each component separately.

Note: role mapping in consulting often requires a lawyer to confirm. Your task here is to produce the first-pass map, not the final legal determination.

### 3. Identify obligations

If your system is high-risk, list which of the 11 provider obligations apply. For each one, state whether your current design satisfies it, partially satisfies it, or does not satisfy it.

If your system triggers transparency obligations under Article 50, identify exactly what disclosure would be required and whether your current design includes it.

If your system is minimal risk, confirm that no specific AI Act obligations apply — and note any other EU law (GDPR, consumer protection) that might still be relevant.

### 4. Gap analysis

For every obligation you identified in step 3 that is not currently met, describe the gap concisely: what is missing, and what would need to change to close it.

This is the core consulting output. Be specific. "Human oversight is insufficient" is not a gap description. "The system outputs a candidate score that is displayed to the hiring manager without any mandatory review step, which fails Article 14's requirement that human overseers be able to intervene before decisions are taken" is a gap description.

### 5. Remediation

For each gap, propose a remediation step. This should be practical: something the team could actually implement. Note where a gap would require legal review or specialist input to resolve correctly.

---

## Core

### Phase 1: Write the system brief

Use the questions from the Kick-off section. Aim for 300–500 words. No jargon. If a non-technical reviewer could not understand it, rewrite it.

### Phase 2: Risk tier classification

Classify your system and justify the classification. Use this template:

> **Tool:** The European Commission's [EU AI Act Compliance Checker](https://ai-act-service-desk.ec.europa.eu/en/eu-ai-act-compliance-checker) can help you cross-check your classification. Use it after you have filled in the table below — not before. Forming your own assessment first is the point of the exercise.

| Question | Your answer |
|---|---|
| Does this system fall under any prohibited category (Article 5)? | |
| Does this system operate in any of the eight Annex III areas? | |
| If Annex III: does it "significantly influence" decisions in that area, or is it narrow/preparatory? | |
| Does this system interact with end users or generate content requiring disclosure (Article 50)? | |
| First-pass risk tier | |
| One-sentence justification citing the specific article or Annex entry | |

If you are unsure between two tiers, state the ambiguity and explain what additional information would resolve it. In a real engagement, this is where you would flag for legal review.

### Phase 3: Role map

Draw or describe the following for your system:

- **Provider:** Who developed the system and placed it on the market (or would, if deployed)?
- **Deployer:** Who uses it in a professional context?
- **Third-party vendors:** Any AI APIs, platforms, or tools embedded in the system? What tier do their own obligations fall under?

For each role, state the key obligations that flow from that role under the AI Act.

Use this template:

| Role | Entity | Key AI Act obligations |
|---|---|---|
| Provider | | |
| Deployer | | |
| Vendor (if applicable) | | |

### Phase 4: Obligation checklist (high-risk only)

If your system is high-risk, complete this checklist. For each obligation, mark **Met**, **Partial**, or **Gap** and add a one-line note.

| Obligation | Article | Status | Note |
|---|---|---|---|
| Risk management system | 9 | | |
| Data and data governance | 10 | | |
| Technical documentation | 11 | | |
| Record-keeping and logging | 12 | | |
| Transparency and user information | 13 | | |
| Human oversight | 14 | | |
| Accuracy, robustness, cybersecurity | 15 | | |
| Conformity assessment | 43 | | |
| EU declaration of conformity + CE marking | 47–48 | | |
| Registration | 49 | | |
| Post-market monitoring | 72 | | |

If your system is not high-risk, skip this table and proceed to Phase 5.

### Phase 5: Gap analysis and remediation plan

For each Gap or Partial in your checklist (or, for non-high-risk systems, any transparency gap or parallel legal issue), write a brief entry:

**Gap [number]**
- **Obligation:** which requirement is not met
- **Current state:** what your design currently does
- **Required state:** what the regulation requires
- **Remediation:** what change would close the gap
- **Escalation needed?** Yes / No — and if yes, to whom (lawyer, data protection officer, third-party conformity body)

### Phase 6: Compliance memo

Write a one-page compliance memo addressed to a fictional "Head of Product" at your Project 3 client. It should cover:

1. **System classification** — one sentence stating the tier and the basis
2. **Role map** — who is provider, who is deployer
3. **Key findings** — the top two or three compliance gaps, stated in plain language
4. **Recommended next steps** — what to do, in what order, and what needs external review
5. **Caveats** — what this memo is not (a legal opinion, a conformity assessment, a certification)

Keep the tone professional. Avoid jargon. This memo should be readable by a non-technical stakeholder.

---

## Reinforce

If you finish the core tasks early:

- Review your system brief for any components you might have minimized or glossed over (e.g., a third-party API that makes inferences). Does the compliance picture change if you include them?
- Identify one design decision you made earlier in the course that, in hindsight, creates a compliance burden. What would you have done differently?

## Stretch

Pick the single most significant gap you identified and draft the artifact needed to close it:

- A one-page logging policy
- A transparency notice for end users
- A human oversight procedure (who reviews, what they check, how overrides are recorded)
- A draft FRIA scope (who is affected, what rights are at risk, what mitigation is proposed)

Keep it to half a page. The goal is to experience what remediation actually looks like, not to produce a final legal document.

---

## Submission Guidelines

Submit one `lab_proof.md` with the code or workflow export, one run or query with its input, the evidence it produced, the final output, and one failure or limitation you hit.

- Make `lab_proof.md` the entry point for the reviewer.
- Keep supporting files next to it and link them from `lab_proof.md`.

## Progressive tips and templates

Use this section after you try the core path.

### Tip 1: Complete one checkpoint

Finish one task and record its evidence before you start the next task.

### Tip 2: Open only the help for the current task

If the lab contains a collapsed code block, open the block for the current step. The block is a partial template. It is not the complete solution.

### Tip 3: Ask for one missing piece

If you are stuck, state the task, the result you expected, the result you observed, and the smallest check you tried.

## Learning flow and CFU

Use this workflow for the lab.

1. Complete the core path before you start optional work.
2. Work on one step at a time. Use a 20-minute work block.
3. After each block, write one sentence: what changed, what you observed, or what you will check next.
4. If you are stuck for 10 minutes, stop. Record the symptom, two possible causes, and the smallest next check.
5. Use AI for explanation, review, or debugging. Keep the final code, evidence, and decisions in your own files.

### CFU check

Submit `lab_proof.md` with these five items:

- The lab goal and the artifact that you changed.
- One input or run and the evidence that it produced.
- The final output.
- One failure, limitation, or unanswered question.
- One reusable rule for your next lab.

Use short sentences. Name files, commands, inputs, and outputs. This check supports clear technical writing, focused task steps, and structured reflection.
