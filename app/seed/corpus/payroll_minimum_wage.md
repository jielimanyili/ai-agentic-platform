# State Minimum Wage and Payroll Compliance

> Seed content — refine with exact figures from TriNet domain knowledge before demoing.

Payroll compliance is **state-by-state** and frequently changes. An employer operating across
multiple states must track the minimum wage, overtime rules, and pay-frequency rules for **each
state where employees work** — not where the company is headquartered.

## Minimum wage

- The federal minimum wage is a **floor**, not a ceiling — many states set a higher rate.
- Some states index their minimum wage to inflation and adjust it **annually**.
- Certain **cities and counties** set a higher local minimum than the state rate (e.g., California
  municipalities).

## Overtime

- Federal law requires overtime at **1.5x** for hours over 40 in a workweek (for non-exempt
  employees).
- A few states add **daily overtime** rules (e.g., hours over 8 in a day) that differ from federal
  law.

## Pay frequency

- States differ on how often employees must be paid (weekly, biweekly, semimonthly, monthly).
- Frequency often depends on the type of worker (manual vs. salaried).

## Why this matters for RAG

A payroll question — "what is the minimum wage in Washington?" or "is daily overtime owed in
California?" — must be answered with the **specific state's** rule and a citation. Getting the wrong
state's number is not a minor error; it is a wage violation.
