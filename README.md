# GenLayer Milestone Escrow

Minimal but complete GenLayer project for adjudicating milestone delivery.

The app models a common builder workflow: a client writes a milestone spec, a builder submits delivery evidence, and GenLayer validators use AI consensus to decide whether the work satisfies the spec.

## What It Includes

- `contracts/milestone_escrow.py` — Intelligent Contract with AI-based evidence review.
- `app/index.html` — small browser UI for preparing deployment and evidence submissions.
- `contracts/hello.py` — basic reference contract from the GenLayer docs.

## Use Case

Freelance, grant, bounty, and agent-task payments often depend on subjective questions: "Did this delivery meet the written milestone?" Deterministic smart contracts cannot judge screenshots, text, repo links, or natural-language requirements. GenLayer can, because validators can run LLM-backed reasoning and reach consensus on the result.

## Contract Flow

1. Deploy `MilestoneEscrow` with a milestone title and acceptance criteria.
2. A builder submits evidence such as a GitHub URL, demo URL, or notes.
3. The contract asks validators whether the evidence satisfies the criteria.
4. The accepted/rejected result is stored on-chain with a short reason.

## Deploy

Deploy the escrow contract with GenLayer Studio:

1. Open https://studio.genlayer.com/contracts
2. Add or import `contracts/milestone_escrow.py`
3. Set constructor arguments:
   - `title`
   - `criteria`
4. Click `Deploy`

Or deploy with the CLI:

```bash
genlayer deploy --contract contracts/milestone_escrow.py --args \
  "Landing Page Delivery" \
  "The submitted GitHub repository must include a usable GenLayer contract and an app UI."
```

To deploy through Studio's RPC:

```bash
genlayer deploy --contract contracts/milestone_escrow.py \
  --rpc https://studio.genlayer.com/api \
  --args "Landing Page Delivery" "The repo must include a GenLayer contract and frontend."
```

## Frontend Demo

Open `app/index.html` in a browser. It helps format constructor arguments and evidence text for the deployed contract.
