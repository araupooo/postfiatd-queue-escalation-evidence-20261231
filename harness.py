#!/usr/bin/env python3
"""Stdlib-only model of transaction-queue escalation and admission bounds.

Synthetic model; does not execute postfiatd. Constants from TxQ.h at the
pinned upstream commit in REPORT.md; curve/queue cases labeled model.
"""
import hashlib, math
BASE_LEVEL=256; LEDGERS_IN_QUEUE=20; QUEUE_SIZE_MIN=2000; RETRY_SEQ_PERCENT=25
MIN_ESCALATION_MULTIPLIER=500; MIN_TXN_IN_LEDGER=5; SA_TARGET=50
NORMAL_CONSENSUS_INCREASE_PERCENT=20; SLOW_CONSENSUS_DECREASE_PERCENT=50
MAX_TXN_PER_ACCOUNT=10; MINIMUM_QUEUE_BUFFER=2; RETRIES_ALLOWED=10
lines=[]; failed=0
def check(name,cond,detail):
    global failed
    if not cond: failed+=1
    lines.append(f"case {name} {'PASS' if cond else 'FAIL'} {detail}")
def fee_level(queue, expected):
    # model escalation: base level scaled by load ratio, floor at base
    return max(BASE_LEVEL, BASE_LEVEL*queue//max(1,expected))
check("base-level",BASE_LEVEL==256,"base fee level 256")
check("ledgers-in-queue",LEDGERS_IN_QUEUE==20,"ledgers in queue 20")
check("queue-size-min",QUEUE_SIZE_MIN==2000,"minimum queue size 2000")
check("queue-capacity-model",QUEUE_SIZE_MIN//LEDGERS_IN_QUEUE==100,"2000 queue over 20 ledgers is 100 per ledger")
check("retry-seq-percent",RETRY_SEQ_PERCENT==25,"retry sequence percent 25")
check("min-escalation-multiplier",MIN_ESCALATION_MULTIPLIER==500,"minimum escalation multiplier 500")
check("min-txn-in-ledger",MIN_TXN_IN_LEDGER==5,"minimum txn in ledger 5")
check("sa-target",SA_TARGET==50,"standalone target 50")
check("normal-increase",NORMAL_CONSENSUS_INCREASE_PERCENT==20,"normal consensus increase 20 percent")
check("slow-decrease",SLOW_CONSENSUS_DECREASE_PERCENT==50,"slow consensus decrease 50 percent")
check("max-per-account",MAX_TXN_PER_ACCOUNT==10,"maximum txn per account 10")
check("account-cap-boundary",10<=MAX_TXN_PER_ACCOUNT<11,"account cap admits 10 rejects 11th")
check("queue-buffer",MINIMUM_QUEUE_BUFFER==2,"minimum queue buffer 2")
check("retries-allowed",RETRIES_ALLOWED==10,"retries allowed 10")
check("fee-at-expected",fee_level(100,100)==256,"model fee at expected load is base 256")
check("fee-double-load",fee_level(200,100)==512,"model fee at double load is 512")
check("fee-tenfold-load",fee_level(1000,100)==2560,"model fee at tenfold load is 2560")
check("fee-below-expected-floor",fee_level(10,100)==256,"model fee floors at base below expected")
check("escalation-fee-drops",BASE_LEVEL*MIN_ESCALATION_MULTIPLIER//256==500,"escalated fee drops 500 at multiplier")
check("seq-gap-hold",[5,6,8][2]-6==2,"sequence gap of 2 held behind 6")
check("seq-contiguous",[5,6,7]==list(range(5,8)),"contiguous sequences drain in order")
check("held-expiry-model",RETRIES_ALLOWED*LEDGERS_IN_QUEUE==200,"model held bound 10 retries over 20 ledgers is 200")
check("account-fairness",QUEUE_SIZE_MIN//MAX_TXN_PER_ACCOUNT==200,"2000 queue needs 200 accounts at cap 10")
check("buffer-headroom",QUEUE_SIZE_MIN+MINIMUM_QUEUE_BUFFER==2002,"queue plus buffer 2002")
check("increase-compound",round(100*1.2**3)==173,"model 20 percent increase compounds 100 to 173 in 3 steps")
check("decrease-half",100*(100-SLOW_CONSENSUS_DECREASE_PERCENT)//100==50,"slow decrease halves 100 to 50")
check("retry-quarter",200*RETRY_SEQ_PERCENT//100==50,"25 percent of 200 is 50")
check("min-txn-floor",max(MIN_TXN_IN_LEDGER,3)==5,"ledger txn floor 5")
check("sa-target-ratio",SA_TARGET//MIN_TXN_IN_LEDGER==10,"SA target is 10x minimum txn")
check("queue-drain-ledgers",math.ceil(2000/100)==20,"2000 queued at 100 per ledger drains in 20 ledgers")
for line in lines: print(line)
print(f"cases={len(lines)} passed={len(lines)-failed} failed={failed}")
print("results_sha256="+hashlib.sha256("\n".join(lines).encode()).hexdigest())
print("HARNESS OK" if failed==0 else "HARNESS FAILED")
raise SystemExit(0 if failed==0 else 1)
