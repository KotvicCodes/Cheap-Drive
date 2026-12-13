# Testing recovery without the event server

On 15 November we tested the live runner against simulated HTTP and
WebSocket failures. The tests used the real kit, gzip journals and JSON
checkpoints. They simulated time and network latency, but the storage
test delayed the actual sync for ten seconds.

The simulated week began with 18 of 20 orders on time. This triggered
Prime’s conservative intake rule at minute 1,296 and let us check whether
a restart restored both the flag and the policy.

## What survived a restart

We killed the process 15 times at five points between recording an action
and saving its receipt. Every restart recovered the 12 accepted requests,
the outstanding delivery, its driver job and the intake rule.

**Three restarts sent a quote twice.** Each time, the server had accepted
the first attempt but the runner died before saving the reply. The simulated
server rejected the repeat. A local checkpoint alone cannot settle an
unknown write on another machine.

| Failure | Observed behavior |
| --- | --- |
| Connection drops during a burst | Replaying the boundary event still produced one quote per request for all 12 requests. |
| Stream goes silent | The client stayed connected for 305 idle reads. Clock checks and checkpoint writes could continue even though no events arrived. |
| HTTP 409, 429 or 5xx during connection setup | The runner closed the failed socket, reconnected and answered all four requests. |
| HTTP timeout or repeated rate limits | Recovery handled fresh requests. Waiting for retries could still use up an older request’s entire deadline. |
| One rejected quote among 55 | The runner kept the other 54 receipts across two batches. |
| Broken checkpoint or truncated journal | Replay used readable records. Four receipts survived a missing gzip footer. Lost receipts cannot be reconstructed exactly. |
| Slow disk | A ten-second background sync let all 64 quotes through. Shutdown waited for the write. |
| Full disk | The intent write failed before submission. After space returned, the restarted runner answered all four open requests. |

In the burst test, 64 requests arrived at minute 1,310 and expired at 1,325.
With 40 ms of simulated latency per call and 20 actions per second, the
last receipt came at minute 1,322.8. Slower calls or simultaneous driver
bookings could consume the remaining time.

## Repeat the tests

With the official kit installed, run the [offline suite](../reference.md#checks).
The focused cases are in [faults](../../tests/test_final_faults.py),
[restarts](../../tests/test_final_hardening.py) and
[output handling](../../tests/test_final_output.py).
