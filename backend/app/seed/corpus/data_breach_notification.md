# State Data-Breach Notification Requirements

> Seed content — refine with exact figures from TriNet domain knowledge before demoing.

Data-breach notification laws are **state-by-state**, not federal. All 50 states (plus DC,
Guam, Puerto Rico, and the US Virgin Islands) have enacted laws that require an organization to
notify affected individuals when their personal information is exposed in a breach. The trigger,
the deadline, and the required content all vary by state.

## Common triggers

Most states require notification when there is **unauthorized acquisition** of computerized data
containing **personal information** — commonly a first name (or first initial) + last name combined
with one or more data elements such as:

- Social Security number
- driver's license or state ID number
- financial account number + PIN/password
- medical or health-insurance information

## Deadlines (vary by state)

- Most states require notice **"in the most expedient time possible, without unreasonable delay."**
- Some states specify a hard window — commonly **30 to 60 days** from discovery.
- A handful of states require notice to the state attorney general or a state agency **before** or
  **concurrently with** consumer notice (often with a threshold on the number of affected residents).

## State examples (verify exact figures)

- **California** — notice "in the most expedient time possible, without unreasonable delay";
  notification to the Attorney General required when a single breach affects **more than 500
  California residents**.
- **New York** — notice to the Attorney General, the Department of State, and the State Police
  **without unreasonable delay**; no strict numeric threshold for reporting.
- **Texas** — notice "as quickly as possible," and to the Attorney General if **more than 250
  residents** are affected.

## Why this matters for RAG

Compliance questions are **state-specific and exact** — "what is the deadline in California?" must
return the California answer with a citation, never a blended or hallucinated number. This is the
canonical case for retrieval-augmented generation: the model must ground its answer in the retrieved
state's text.
