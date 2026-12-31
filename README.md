# postfiatd Queue Escalation Evidence

Technical evidence pack modeling transaction-queue admission and fee escalation bounds against pinned upstream `0085a1ff885d6a446369cf73a4430f75af22be55`.

Contents: REPORT.md, INDEX.md, harness.py (stdlib model, does not execute postfiatd), verify_upstream.sh, ci-evidence.md, logs/ and MANIFEST.sha256 (CI-generated).

Run:

```sh
python3 harness.py
bash verify_upstream.sh
sha256sum -c MANIFEST.sha256
```
