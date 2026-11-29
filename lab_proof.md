# Lab proof · Audit your own project

**Project 3 · Nilaris pump schema discovery · Armin Seyfi · 29 November 2026**

**First-pass conclusion.** Nilaris is a non-high-risk system with potential Article 50 transparency duties. The pilot should provide an AI notice and confirm which generated outputs require detectable, machine-readable marking. The three pre-pilot priorities are transparency, handling personal data in real documents, and AI literacy for reviewers. [EU AI Act assessment](ai-act-assessment.md).

## Submission map

| File | Contents |
| --- | --- |
| [System brief](system-brief.md) | Phase 1, intended use, inputs, outputs, affected people and human approval |
| [Assessment and remediation](ai-act-assessment.md) | Phases 2–5, classification, role map, obligations, gaps and design reflection |
| [Compliance memo](compliance-memo.md) | Phase 6, one-page memo for the fictional client's Head of Product |
| [Workflow diagram source](workflow/nilaris-workflow.mmd) | Reconstructed overview of the audited production path, with the proposed Excel step |
| [Replay code](workflow/replay_excerpt.py) and [dependency](workflow/requirements.txt) | Executable audit reproduction that loads an approved-field excerpt and exports it |
| [Input](evidence/live-p-excerpt.json), [query readback](evidence/replay-readback.json) and [Excel output](evidence/approved-schema-excerpt.xlsx) | Input excerpt, recorded replay output and verified workbook |

## Recorded Project 3 run · 15 November 2026

| Step | Evidence from project reports |
| --- | --- |
| Input and acquisition · Plan163 | Read-only capture of one retained revision of the synthetic Drive PDF `P.pdf`, 1,505 bytes. The report recorded nine successful HTTP requests and checksum abbreviation `4fb883…336c34`. The original document and full logs are outside this package. |
| Processing and evidence · Plan164 | The retained bytes yielded four observations. `Flow rate: 12 m3/h`, `Pressure: 6 bar` and `Material: Cast iron` were technical. `Delivery: Six weeks` was logistical evidence. This run used the deterministic fixture path. |
| Expert review and persisted output · Recovery169 | The owner changed `Flow rate` to `Volumetric flow rate`, saved draft revision 1 and explicitly approved the complete schema as version 1. The project report recorded two matching backend readbacks and two matching UI readbacks. The lab includes one confirmed field from the approved version. It does not infer the disposition of the other candidates. |
| Model evidence · Experiment172, separate on 16 November | A model-backed run completed on two frozen synthetic PDFs using OpenAI. The reported evaluation found 8/8 expected observations and 8/8 technical candidates. A generated candidate was edited, saved, reloaded and approved on an isolated test record. The Drive fixture run above used no model call. |

## Reproduced query and workbook · 29 November 2026

Run these commands from the repository root with Python 3.11 or newer. The replay needs no credentials or network calls after dependency installation.

```sh
python -m pip install -r workflow/requirements.txt
python workflow/replay_excerpt.py evidence/live-p-excerpt.json evidence/approved-schema-excerpt.xlsx
```

The program reads the synthetic excerpt, inserts the recorded approval projection into an in-memory SQLite database, queries the pinned version, writes the workbook and reopens it to compare every row with the query result. This exercises the export handoff against the confirmed excerpt. The live application used PostgreSQL, and the submitted code is an audit reproduction of the recorded excerpt. The historical project reports are the source for the Drive, model and application approval steps.

| Approved version | Saved revision | Source | Approved field | Source evidence excerpt |
| --- | --- | --- | --- | --- |
| 1 | 1 | P.pdf | Volumetric flow rate | Flow rate: 12 m3/h |

The workbook matched the query row, and the replay verified that a query for the next version had no record. In a separate negative check, substituting the logistical observation as technical evidence produced an error and no workbook.

**Observed evidence limitation.** No application-generated Excel file for the original live Drive run was available. This lab's Excel artifact contains a verified local export of one approved field. It provides no evidence of a live PostgreSQL-to-Excel implementation, a full approved schema export, or the adequacy of any Article 50 marking technique. The separate semantic test also left cross-document reasoning unevaluated.
