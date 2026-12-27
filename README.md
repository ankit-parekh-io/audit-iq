# AuditIQ

ContextCon · Challenge 7 · Show Your Work

A procurement reviewer follows the policy, checkpoint and outcome behind each request.

Open AuditIQ.html from the extracted ZIP. Select R108 and replay the policy. Expand the operations and compare R107 at the exact limit.

[Live Meko verification](https://github.com/ankit-parekh-io/audit-iq/actions/runs/52143701340) · [Pitch](./AuditIQ-Pitch.pdf) · [Video](./AuditIQ.mp4)

## Design and limits

Intake retrieves P17 and writes a checkpoint with the synthetic request. The router receives only its key. It reloads the checkpoint, verifies the policy version, runs the rules and writes the result. An auditor reads back the saved record and checks equality. The 12 cases produce 62 events including the initial policy write and one simulated interruption. The decision ledger records application operations, ranks and timing. No model calls, tokens or inference charges.

In R108 the application records a simulated pause after intake and calls resume using the checkpoint key. This models a handoff boundary, not recovery from a real system crash. Browser replay recalculates the decision locally without another write. No external orders or financial transactions occur. Run python3 report.py to regenerate audit.md from live.json.

## Reproduce

Use Python 3.10+ from the extracted directory. The interactive viewer replays the supplied live results locally. No live credentials are bundled.

    python3 -m unittest
    python3 main.py
    python3 dashboard.py

Offline mode writes fixture.json. The viewer reads only live.json at build time. For a fresh run start [Meko](https://docs.mekodata.ai/quick-start/) with meko-cli on PATH and use a copy of this folder. Each invocation creates new synthetic datapacks and leaves them for inspection. Live mode never silently switches to fixtures.

    python3 main.py --live
    python3 report.py
    python3 dashboard.py

The recorded run used the official Meko 1.20261215.0 Linux x64 release. The temporary verification workflow was removed. The slides and video document that run. All records are synthetic.
