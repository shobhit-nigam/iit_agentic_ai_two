# Participant assignments
## Foundation (10 min)
Use 01_streaming.py for a travel helpdesk. Request three versus eight steps. Record first visible text and completion latency for each. Deliver a table and explain why streaming is not necessarily faster.
## Application (15 min)
Use 02_async.py with six retail support tickets. Add a semaphore of two. Record sequential and concurrent elapsed times. Acceptance: no more than two requests in the protected section; preserve results.
## Advanced (20 min)
Build a typed retail returns classifier with category damaged/wrong_item/other, eligible boolean and nonempty summary. Add mock success, missing parsed output, invalid category and extra-field tests. Acceptance: all offline tests pass; separately evaluate three reviewed live cases.
