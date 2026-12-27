# AuditIQ decision report

Synthetic queue. No purchase orders were placed. All agents are deterministic and incur zero model tokens or fees.

Approve 5 · Review 5 · Return 2

## R101 — Approve

Supplies · USD 120 · Quote attached · P17

The quote is present, the amount is within the limit and the category is eligible.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 2 | Intake | read | procurement-P17 | 1 | 20.474 |
| 3 | Intake | write | R101-ready | - | 136.117 |
| 4 | Router | read | R101-ready | 1 | 18.24 |
| 5 | Router | write | R101-final | - | 19.709 |
| 6 | Auditor | read | R101-final | 1 | 18.564 |

## R102 — Review

Equipment · USD 380 · Quote attached · P17

Equipment needs a second reviewer regardless of price.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 7 | Intake | read | procurement-P17 | 1 | 14.688 |
| 8 | Intake | write | R102-ready | - | 16.574 |
| 9 | Router | read | R102-ready | 2 | 16.89 |
| 10 | Router | write | R102-final | - | 19.966 |
| 11 | Auditor | read | R102-final | 1 | 23.338 |

## R103 — Review

Printing · USD 720 · Quote attached · P17

The amount exceeds the USD 500 limit.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 12 | Intake | read | procurement-P17 | 1 | 25.621 |
| 13 | Intake | write | R103-ready | - | 19.269 |
| 14 | Router | read | R103-ready | 3 | 16.902 |
| 15 | Router | write | R103-final | - | 13.843 |
| 16 | Auditor | read | R103-final | 1 | 17.851 |

## R104 — Return

Supplies · USD 430 · Quote missing · P17

The request is missing a quote.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 17 | Intake | read | procurement-P17 | 1 | 13.895 |
| 18 | Intake | write | R104-ready | - | 13.9 |
| 19 | Router | read | R104-ready | 4 | 16.286 |
| 20 | Router | write | R104-final | - | 14.131 |
| 21 | Auditor | read | R104-final | 1 | 18.92 |

## R105 — Approve

Printing · USD 200 · Quote attached · P17

The quote is present, the amount is within the limit and the category is eligible.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 22 | Intake | read | procurement-P17 | 1 | 14.326 |
| 23 | Intake | write | R105-ready | - | 14.612 |
| 24 | Router | read | R105-ready | 5 | 15.056 |
| 25 | Router | write | R105-final | - | 14.392 |
| 26 | Auditor | read | R105-final | 1 | 16.305 |

## R106 — Review

Equipment · USD 950 · Quote attached · P17

The amount exceeds the USD 500 limit.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 27 | Intake | read | procurement-P17 | 1 | 22.55 |
| 28 | Intake | write | R106-ready | - | 16.861 |
| 29 | Router | read | R106-ready | 6 | 15.446 |
| 30 | Router | write | R106-final | - | 12.939 |
| 31 | Auditor | read | R106-final | 1 | 16.606 |

## R107 — Approve

Printing · USD 500 · Quote attached · P17

The quote is present, the amount is within the limit and the category is eligible.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 32 | Intake | read | procurement-P17 | 1 | 16.312 |
| 33 | Intake | write | R107-ready | - | 12.876 |
| 34 | Router | read | R107-ready | 7 | 18.638 |
| 35 | Router | write | R107-final | - | 289.111 |
| 36 | Auditor | read | R107-final | 1 | 15.892 |

## R108 — Review

Supplies · USD 501 · Quote attached · P17

The amount exceeds the USD 500 limit.

A simulated interruption followed the checkpoint. Routing resumed from Meko and wrote one final decision.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 37 | Intake | read | procurement-P17 | 1 | 14.41 |
| 38 | Intake | write | R108-ready | - | 14.095 |
| 39 | Router | simulated interruption | R108 | - | 0.0 |
| 40 | Router | read | R108-ready | 8 | 16.962 |
| 41 | Router | write | R108-final | - | 13.441 |
| 42 | Auditor | read | R108-final | 1 | 14.5 |

## R109 — Return

Equipment · USD 240 · Quote missing · P17

The request is missing a quote.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 43 | Intake | read | procurement-P17 | 1 | 12.469 |
| 44 | Intake | write | R109-ready | - | 12.726 |
| 45 | Router | read | R109-ready | 9 | 17.985 |
| 46 | Router | write | R109-final | - | 14.446 |
| 47 | Auditor | read | R109-final | 1 | 17.801 |

## R110 — Approve

Printing · USD 210 · Quote attached · P17

The quote is present, the amount is within the limit and the category is eligible.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 48 | Intake | read | procurement-P17 | 1 | 15.418 |
| 49 | Intake | write | R110-ready | - | 12.747 |
| 50 | Router | read | R110-ready | 10 | 17.153 |
| 51 | Router | write | R110-final | - | 16.027 |
| 52 | Auditor | read | R110-final | 1 | 16.943 |

## R111 — Approve

Supplies · USD 80 · Quote attached · P17

The quote is present, the amount is within the limit and the category is eligible.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 53 | Intake | read | procurement-P17 | 1 | 16.167 |
| 54 | Intake | write | R111-ready | - | 14.301 |
| 55 | Router | read | R111-ready | 7 | 17.528 |
| 56 | Router | write | R111-final | - | 16.261 |
| 57 | Auditor | read | R111-final | 1 | 18.88 |

## R112 — Review

Equipment · USD 410 · Quote attached · P17

Equipment needs a second reviewer regardless of price.

| Event | Agent | Operation | Record | Rank | ms |
|---|---|---|---|---|---|
| 58 | Intake | read | procurement-P17 | 1 | 13.213 |
| 59 | Intake | write | R112-ready | - | 14.932 |
| 60 | Router | read | R112-ready | 6 | 16.757 |
| 61 | Router | write | R112-final | - | 15.87 |
| 62 | Auditor | read | R112-final | 1 | 17.363 |
