# Rewind Assam — Land Record Time Machine

Proof-of-concept code for the **India Conference at Harvard 2027 Policy Hackathon**, Problem Statement 2 (*Land Records as Public Rails*, Government of Assam), Track B with Track A access terms.

> **Synthetic data only.** All names, dag numbers and order numbers in this repo are invented. No real land records or personal data are used.

## Idea

Assam's digital land record shows the present well, but its past lives in paper and scanned registers, and resurveys renumber dags with no single old-to-new link. The Time Machine re-expresses each parcel's history as an **append-only, hash-chained chain of dated events** (settlement, mutation, partition, correction, resurvey). The record as it stood on any date is computed by **replaying events up to that date**.

### Policy view

![Policy architecture](docs/architecture-policy.png)

### Implementation architecture

![Implementation architecture](docs/architecture-implementation.png)

Amber = AI proposes, rose = a field officer decides, green = deterministic code and storage, blue = access and assurance. Diagram sources: `docs/arch_policy.tex`, `docs/arch_impl.tex` (TikZ).

Design principles:

- **Software proposes, people confirm.** Document AI and map-overlay matching only propose events and dag links; a Lat Mandal or Supervisor Kanungo confirms them.
- **Computed, never generated.** The replay engine is deterministic code. No model-written text enters a record.
- **Two dates per event:** legal effective date and register entry date.
- **Reliability grades:** Green (digital, order-linked), Amber (extracted and staff-confirmed), Red (gap or contradiction). Every output is marked *Not a certified record*.
- **Dag lineage:** a query on a new dag follows resurvey edges back to old dags.

## Run the proof of concept

This repo currently contains the core replay engine on synthetic data. Document AI, dag lineage matching, the confirmation UI and the consent-gated API are on the roadmap below and will be built end to end for the final brief.

Python 3.9+, standard library only:

```bash
python timemachine_demo.py
```

It answers "dag 113 as on 2008-01-01" and "dag 113 as on 2026-01-01" for a synthetic village, following the 2015 resurvey back to old dag 45, flagging a missing partition order (Red) and an area mismatch (Amber).

## Roadmap (final brief, Jan 2027)

- Load the organisers' sample village (Jamabandi, Chitha, mutation history, map versions)
- OCR/extraction for Assamese and Bengali scanned registers, with a confirmation UI
- Map-overlay dag lineage from map versions
- Evaluation against the 100 hand-verified cases
- Consent-gated API sandbox implementing the draft access terms
