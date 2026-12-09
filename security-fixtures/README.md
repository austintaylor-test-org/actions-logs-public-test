# Synthetic security analytics fixtures

**Public test data, not application code. Do not install these dependencies.**

This directory exists solely to populate security analytics screenshots. The
SARIF findings are fabricated and point at harmless text. The dependency
versions are genuinely covered by published advisories, but are never installed,
imported, built, or executed here. There are no credentials or deployed services.
The existing Actions log secret-scanning test is independent and unchanged.

## Code scanning

`code-scanning.sarif` contains six labeled findings: one critical, two high, two
medium, and one low. Its tool is `SOA synthetic fixtures (NOT CodeQL)`, with a
stable `soa-synthetic-fixtures` upload category and stable finding fingerprints.
It is not a CodeQL analysis, PR protection result, or Copilot Autofix outcome.

The manual-only `SOA synthetic security fixtures` workflow uploads the report
using pinned official actions. It runs no application or dependency code.
After separately approving and applying these files to the default branch, run:

```sh
gh workflow run soa-security-fixtures.yml \
  --repo austintaylor-test-org/actions-logs-public-test --ref main
```

Default-branch files and a successful, processed upload are prerequisites for
default-branch analytics. A branch-only upload is not a substitute. Inspect the
Actions run, code-scanning analyses, and alert APIs before reporting success.

## Dependency alerts

`dependencies/requirements.txt` is an inert pip manifest with three direct
dependencies. Examples of matching advisories, checked when preparing it:

- Jinja2 2.11.2: GHSA-cpwx-vrp4-4pq7 (medium).
- urllib3 1.26.4: GHSA-vxq7-64xx-v4gw (high).
- requests 2.25.0: GHSA-9wx4-h78v-vm56 (medium).

Dependency graph ingestion and Dependabot alerts must be enabled. Alerts are
generated asynchronously from the default branch; the exact count depends on
current advisory matching. Verify manifest discovery in the dependency graph
and actual alerts via the API. No install or lockfile generation is needed.
There is deliberately no Dependabot update schedule or automatic PR creation.

## Legitimate lifecycle exercises (separate approval required)

For synthetic code-scanning fixed states, remove selected SARIF results and
their text markers in a real commit, adjust remaining location line numbers,
then upload again on the same branch with the same tool/category. An analysis
in which a finding disappears can mark it fixed. Restore that fixture in another
real commit and analyze again to exercise recurrence; verify the resulting
state rather than assuming it. Rule identities and fingerprints must stay stable.
These remain synthetic scanner lifecycle events, never genuine code fixes.

Dismiss a generated alert as `used in tests`, with a comment identifying this
fixture, then reopen it through the supported alert API/UI. These are real
current-time state transitions. Do not modify the existing secret alerts.
Dependabot fixed states require replacing/removing affected manifest entries
and waiting for re-ingestion; reopening a dismissed alert is a separate action.

### Applied lifecycle scenario

`code-scanning-followup.sarif` is identical to `code-scanning.sarif` except it
omits the `soa-synthetic/low` result. Dispatching the workflow with
`-f variant=followup-low-fixed` uploads it under the same category, so that
synthetic alert is marked fixed; `findings.txt` is intentionally unchanged.
Separately, one synthetic alert was dismissed as `used in tests` and another was
dismissed then reopened via the API. Re-running with `variant=initial` would
reintroduce the low finding.

Actual CodeQL PR coverage requires supported source code, actual CodeQL analysis
on a real PR, and any required default-branch workflow setup. Merged/fixed PR
metrics require real reviewed/merged test PRs and findings detected by CodeQL,
not this external SARIF tool. No PRs or CodeQL enablement are included here.
Autofix requires eligible real findings and actual Autofix activity; AI findings
and blocked-push metrics require their own genuine supported events. None are
claimed or fabricated by these fixtures.

All timestamps come from GitHub at execution time. Historical daily buckets
cannot be backfilled by these files. Analytics may lag the underlying APIs.
No SOA data stores, stafftools, or historical timestamps are modified.
