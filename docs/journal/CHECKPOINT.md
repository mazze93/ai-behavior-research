# Checkpoint — 2026-10-16

- [x] Source, design intent, licensing route and rollback inspected.
- [x] Implementation and deterministic static staging.
- [x] Browser and integration verification; touch-device check remains unverified.
- [x] Commit/push review surface (codex/charcoal-porcelain).

Read docs/research-hub/charcoal-porcelain.md and the dated validation receipt.
Production shipped on 2026-10-16 from signed aee386e; see the deployment receipt.
Local preview uses port 4318. Its release-list unavailable state reflects the
absence of a production database in local development. The live release index
was verified separately and retains both original technical smoke releases.

## Iteration 2

- [x] Preserve pushed baseline 3689dad.
- [x] Original study-specific SVG profiles, temporary previews and pinned selection.
- [x] Compact 76px desktop / 98px mobile header with 44px link targets.
- [x] Browser verification, full repository tests, staging and Worker dry-run.
- [x] Commit/push iteration on PR #11.

See docs/research-hub/study-stage-validation-2026-10-16.json. Actual touch
input remains outside the verified perimeter. Production was subsequently
verified in deployment-landing-2026-10-16.json.

## 2026-10-16 — repository release

- [x] Default branch, existing signatures, tags/releases and source boundaries inspected.
- [x] README, visual, metadata rollback record and next-validation table prepared.
- [x] Full offline suites, image/link checks and source-change perimeter passed.
- [x] Commit and push documentation; exact-commit CI passed.
- [x] Signed annotated tag, GitHub prerelease and attachment/source-archive readback.

Resume with docs/releases/validation-2026-10-16.json; candidate v0.1.0-rc.1.

Publication receipt: docs/releases/publication-2026-10-16.json. The signed tag
remains on the validated source checkpoint; this later record documents actual
GitHub verification and independent download comparisons. No remaining release
publication work. Study limitations remain in the release readiness record.

## 2026-10-16 — production shipment

- [x] Current source/release/production state and rollback verified.
- [x] Exact tagged staging/build and deployment dry-run.
- [x] Web Worker deployment and live metadata/asset readback.
- [x] Browser proof, durable receipt, README status and pushed journal.

Production version 2a0ddd68 at 100%; rollback ea04804c. Full IDs, bytes and
validation boundaries are in docs/research-hub/deployment-landing-2026-10-16.json.
Research source release and open Bearing PR #1 retain their prior scope.

## 2026-10-16 — external review implementation

- [x] Review/addendum and current method/source inspected; rollback recorded.
- [x] Ethics statement and method/study/landing navigation implemented.
- [x] Existing checks, static staging and deployment dry-run pass (51 tests, 72 paths).
- [x] Public deployment and exact-byte/navigation/owner-guard readback.
- [x] Validation receipt, commit/push and private Box handoff complete.

Production version ccc9e98b-5182-4fbb-bf8b-2a54d48edfff runs source
21a096ebce0e41dbd18b47edd406ee3c7a6d0e8e at 100%; rollback is 2a0ddd68.
See ethics-deployment-2026-10-16.json: 46 Worker-origin asset hashes, six
canonical authored-page comparisons, unchanged public bundle bytes/bindings,
owner guards and browser proof. Canonical verification responses include
browser-bridge/edge-challenge insertions; do not call their raw HTML source-exact.
The exact comparison adjustments and raw hashes are recorded separately.
Four private Box revisions and preserved originals are recorded on companion
intentional-fragility PR #8. Site PR #13 preserves this implementation for review.

## 2026-10-16 — cloudflare-repo-ship recheck

- [x] PR #13 merged at d42feaf; exact merge CI passed.
- [x] Merged application/staging source equals deployed 21a096e.
- [x] Fresh checks, workbench, strict deployment dry-run and dependency audits.
- [x] Live version/traffic, 46 asset hashes, six canonical authored comparisons,
  two evidence bundles, binding/runtime preservation and anonymous guards.
- [x] Canonical ethics page reloaded and visible commitments read back.

Production remains ccc9e98b-5182-4fbb-bf8b-2a54d48edfff at 100%. No new
deployment was needed. See docs/research-hub/shipping-audit-2026-10-16.md
and its JSON receipt for next validations. Companion book PR #8 remains open;
private source and working drafts remain private. The audit evidence is
stored alongside the original deployment receipts.

## 2026-11-13 — research lifecycle infrastructure

Last updated: 2026-11-13, all seven phases committed; nothing deployed. Plan is the 2026-11-13 section of PLAN.md.

- [x] Phase 0: pre-flight written and committed; waiting for go-ahead.
- [x] Phase 1: research-object contract, schema and tests.
- [x] Phase 2: method-audit corrections.
- [x] Phase 3: book mechanical publishability and author review packet (intentional-fragility PR #19).
- [x] Phase 4: lifecycle site structure (/lab.html, generated).
- [x] Phase 5: Bearing Table linked as the companion surface (already live; not staged again).
- [x] Phase 6: registry rows to research object (pure builder; no route yet).
- [x] Phase 7: verification, draft PRs and hand-off.

To resume: read this section, then the 2026-11-13 section of PLAN.md, then the
2026-11-13 entries in DECISIONS.md. The book is a second clone at
`/home/user/intentional-fragility` (private; re-attach it in a new session).
Continue at the first unchecked phase.

Needs the author: whether chapter prose may be drafted by the assistant
(default no); D6 attribution of AI-sourced material; Grok and Gemini
transcript attestation (A8); production deployment; any public release of the
book; scope and compliance review before accounts or workspaces are built.

State at close, 2026-11-13: site work is on draft PR #50; book work is on
intentional-fragility draft PR #19. `make test` passes here (52 registry
tests) under Node 22 and Python 3.13. The deploy dry-run did not complete in
the container: its pre-build guard refuses without the generated explorer
gallery, which needs the release bundles and the Rust tool. The landing
public-byte guard passed (15 assets). `/lab.html` is not live; production
still returns 404 for it.

Next, in order: review and merge PR #50; build the gallery and deploy by the
documented manual procedure; then decide whether a route should serve
research objects built from registry rows.

## 2026-11-13, burst 2 — merge and ship

Last updated: 2026-11-13, burst 2 closed with deployment blocked.

- [x] Phase 1: PR #50 merged (117ab0d); intentional-fragility PR #19 merged (f8bf361).
- [x] Phase 2: deployment preparation (toolchain, gallery, tests, dry-run).
- [ ] Phase 3: deploy the web Worker. **Blocked**: one attempt failed at asset upload (401); production unchanged at e9ec6940.
- [ ] Phase 4: live verification.
- [x] Phase 5: preflight record, release note and close-out (no deployment receipt, because nothing deployed).

To resume: phases 3 and 4 need a machine with its own Wrangler login. Follow
docs/research-hub/lifecycle-release-2026-11-13.md. Do not retry from a cloud
session: the asset upload fails there.

## 2026-12-27 — Claude Science bench

- [x] Verifier run in Claude Science on both live releases; hashes match.
- [x] Bench, Analysis desk step 04, receipt, tests and docs.
- [ ] Merge the pull request from `feat/claude-science-bench`.
- [ ] Deploy the web Worker. This also ships `/lab.html`, still 404 in
      production on this date. Follow docs/research-hub/lifecycle-release-2026-11-13.md
      with the new source SHA and a scope that names both changes.
- [ ] After deployment, paste a request from the live page and confirm it runs.
- [ ] Sync the Research mirror to the merge commit.
