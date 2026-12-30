# CI Evidence

- `generate-evidence` (evidence.yml, dispatch): harness, clean-copy byte compare, pin check, manifest, tamper log, final manifest, commits logs+manifest.
- `verify-evidence` (verify.yml, push+dispatch): skips if no manifest; else harness byte-compare, sha256sum -c, tamper detection, pin check.
- `tamper-abort-expected-failure` (tamper.yml, dispatch): appends tamper to harness.py, sha256sum -c; EXPECTED TO FAIL.

Hosted status is as shown on Actions run pages; no result claimed beyond those pages. Pin step can fail transiently on GitHub API rate limits; re-run job.
