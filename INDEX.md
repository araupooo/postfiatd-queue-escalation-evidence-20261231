# Index

| Claim | Case | Source |
|---|---|---|
| Base level 256 | base-level | TxQ.h:64 |
| Queue defaults 20/2000/25/500/5/50 | ledgers-in-queue, queue-size-min, retry-seq-percent, min-escalation-multiplier, min-txn-in-ledger, sa-target | TxQ.h:81-108 |
| Increase/decrease/cap/buffer/retries | normal-increase, slow-decrease, max-per-account, queue-buffer, retries-allowed | TxQ.h:125-160 |
| Fee curve model | fee-at-expected, fee-double-load, fee-tenfold-load, fee-below-expected-floor | model |
| Gap/held model | seq-gap-hold, seq-contiguous, held-expiry-model | model |
| Fairness/drain | account-fairness, queue-drain-ledgers | model arithmetic |

Pin `0085a1ff885d6a446369cf73a4430f75af22be55`; see REPORT.md, logs/, MANIFEST.sha256.
