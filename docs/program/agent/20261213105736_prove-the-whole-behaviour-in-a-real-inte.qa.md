# Task QA: Prove the whole behaviour in a real interactive session

- Task: `20261213105736_prove-the-whole-behaviour-in-a-real-inte`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-13T17:21:51+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python tests/e2e/run_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== SESSION E2E ===
PASS pipes: a fresh session runs for a caller that is not a terminal, without network, container or paid model [the session ran as another process's child over pipes of its own, with no terminal on either side and no controlling terminal for it; the project began with no earlier dialog; model requests were answered through the file bridge with no provider credential]
PASS pipes: answer arrives in pieces before its end [22 live pieces, first piece 'Here is the long answer.', assembled 10940 characters equal to the answer]
PASS pipes: the end of an answer is reported separately [outcome completed for r1 after its last piece]
PASS pipes: no piece arrives after the end is reported [no event of r1 after its outcome]
PASS pipes: two messages sent during an answer survive and run after it in the order they were sent [r2 and r3 were accepted during r1, then answered in that order after its outcome]
PASS pipes: a long and a short request are handled the same way [7501 and 25 characters, all completed and answered in full]
PASS pipes: a multi-line request reaches the work unaltered [7501 characters with line breaks reached the model unchanged]
PASS pipes: the submitted request reads back unaltered [recorded user text 7501 characters equal to the submitted text]
PASS pipes: an interrupted answer keeps its delivered part and is marked [interrupted after 477 of 15625 characters; the recorded answer carries the interrupted mark]
PASS pipes: each action appears as it begins, naming its target [began on README.md then missing.py, in that order]
PASS pipes: each action's state moves to its outcome [README.md completed, missing.py failed with the reason]
PASS pipes: a failed action does not end the session [the answer continued after the failed action]
PASS pipes: the action of one answer stays before that answer [both action states arrived before the answer text]
PASS pipes: reported actions stay in the recorded conversation in order [completed README.md, failed missing.py, then the answer, in that order]
PASS pipes: a request that only reads state produces no proposal [the question about files raised no proposal]
PASS pipes: each change of one answer appears before it is applied [one proposal per change, in order: app/greeting.py created and README.md modified, each with its added and removed lines]
PASS pipes: nothing changes before the decisions are recorded [both files still as they were while their changes awaited a decision]
PASS pipes: accepting one change applies only that change [app/greeting.py applied and README.md left as it was]
PASS pipes: a repeated decision changes nothing [the second decision reported 'accepted' with ok=False and the files are unchanged: True]
PASS pipes: rejecting one change leaves its file as it was and says so [README.md reported unchanged and left as it was, with its rejection stated]
PASS pipes: the request completes with an outcome naming each change [the request completed naming the accepted and the rejected change with the state of each file]
PASS pipes: a rejected change is absent from the files [notes.txt reported unchanged, left as it was, and named as rejected in the request's outcome]
PASS pipes: a change is still undecided when the session ends [p4 proposed docs/changes.md with its added lines and wrote nothing before the session ended]
PASS pipes: the conversation keeps messages, answers, actions and decisions [21 recorded turns: messages, answers, actions, an interrupted answer and both decisions]
PASS pipes: the conversation survives a restart [all 21 turns read back unchanged]
PASS pipes: after reopening a decided change reports its recorded outcome [the earlier accepted change reported its recorded outcome and its file was not written again]
PASS pipes: a change left undecided is offered again after reopening and applied exactly [p4 was shown again unchanged as p4 with no file on disk, and confirming it wrote exactly its added lines and completed the request]
PASS pipes: a message held by an outstanding decision is answered after it [the message was accepted while p4 awaited its decision and its answer began after that request completed]
PASS pipes: earlier history stays readable while a new answer is produced [all 24 earlier turns readable while r10 was answering]
PASS pipes: a message after a restart is answered in the earlier context [the answer used the earlier messages and decisions as context]
PASS pipes: the continuation is appended without altering earlier entries [24 earlier turns unchanged and the new message and answer appended]
PASS pipes: a failure keeps the session open and explains itself [the failure names the cause and the next step, and the earlier dialog is intact]
PASS pipes: the next message after a failure is answered normally [the following message was accepted and answered]
PASS pipes: the observation finishes without leaving a session process behind [all 2 session processes ended after their session closed]
PASS pipes: one continuous session exercises the whole set in order [outcomes in order: r1:completed, r2:completed, r3:completed, r4:interrupted, r5:completed, r6:awaiting_confirmation, r6:completed, r7:awaiting_confirmation, r7:completed, r8:awaiting_confirmation, r8:completed, r9:completed, r10:completed, r11:failed, r12:completed]
PASS terminal: a fresh session runs on a real terminal, without network, container or paid model [the session ran as another process's child with its input and output on a real terminal device (/dev/ttys066), with no window or terminal emulator; the project began with no earlier dialog; model requests were answered through the file bridge with no provider credential]
PASS terminal: answer arrives in pieces before its end [22 live pieces, first piece 'Here is the long answer.', assembled 10940 characters equal to the answer]
PASS terminal: the end of an answer is reported separately [outcome completed for r1 after its last piece]
PASS terminal: no piece arrives after the end is reported [no event of r1 after its outcome]
PASS terminal: two messages sent during an answer survive and run after it in the order they were sent [r2 and r3 were accepted during r1, then answered in that order after its outcome]
PASS terminal: a long and a short request are handled the same way [7501 and 25 characters, all completed and answered in full]
PASS terminal: a multi-line request reaches the work unaltered [7501 characters with line breaks reached the model unchanged]
PASS terminal: the submitted request reads back unaltered [recorded user text 7501 characters equal to the submitted text]
PASS terminal: an interrupted answer keeps its delivered part and is marked [interrupted after 477 of 15625 characters; the recorded answer carries the interrupted mark]
PASS terminal: each action appears as it begins, naming its target [began on README.md then missing.py, in that order]
PASS terminal: each action's state moves to its outcome [README.md completed, missing.py failed with the reason]
PASS terminal: a failed action does not end the session [the answer continued after the failed action]
PASS terminal: the action of one answer stays before that answer [both action states arrived before the answer text]
PASS terminal: reported actions stay in the recorded conversation in order [completed README.md, failed missing.py, then the answer, in that order]
PASS terminal: a request that only reads state produces no proposal [the question about files raised no proposal]
PASS terminal: each change of one answer appears before it is applied [one proposal per change, in order: app/greeting.py created and README.md modified, each with its added and removed lines]
PASS terminal: nothing changes before the decisions are recorded [both files still as they were while their changes awaited a decision]
PASS terminal: accepting one change applies only that change [app/greeting.py applied and README.md left as it was]
PASS terminal: a repeated decision changes nothing [the second decision reported 'accepted' with ok=False and the files are unchanged: True]
PASS terminal: rejecting one change leaves its file as it was and says so [README.md reported unchanged and left as it was, with its rejection stated]
PASS terminal: the request completes with an outcome naming each change [the request completed naming the accepted and the rejected change with the state of each file]
PASS terminal: a rejected change is absent from the files [notes.txt reported unchanged, left as it was, and named as rejected in the request's outcome]
PASS terminal: a change is still undecided when the session ends [p4 proposed docs/changes.md with its added lines and wrote nothing before the session ended]
PASS terminal: the conversation keeps messages, answers, actions and decisions [21 recorded turns: messages, answers, actions, an interrupted answer and both decisions]
PASS terminal: the conversation survives a restart [all 21 turns read back unchanged]
PASS terminal: after reopening a decided change reports its recorded outcome [the earlier accepted change reported its recorded outcome and its file was not written again]
PASS terminal: a change left undecided is offered again after reopening and applied exactly [p4 was shown again unchanged as p4 with no file on disk, and confirming it wrote exactly its added lines and completed the request]
PASS terminal: a message held by an outstanding decision is answered after it [the message was accepted while p4 awaited its decision and its answer began after that request completed]
PASS terminal: earlier history stays readable while a new answer is produced [all 24 earlier turns readable while r10 was answering]
PASS terminal: a message after a restart is answered in the earlier context [the answer used the earlier messages and decisions as context]
PASS terminal: the continuation is appended without altering earlier entries [24 earlier turns unchanged and the new message and answer appended]
PASS terminal: a failure keeps the session open and explains itself [the failure names the cause and the next step, and the earlier dialog is intact]
PASS terminal: the next message after a failure is answered normally [the following message was accepted and answered]
PASS terminal: the observation finishes without leaving a session process behind [all 2 session processes ended after their session closed]
PASS terminal: one continuous session exercises the whole set in order [outcomes in order: r1:completed, r2:completed, r3:completed, r4:interrupted, r5:completed, r6:awaiting_confirmation, r6:completed, r7:awaiting_confirmation, r7:completed, r8:awaiting_confirmation, r8:completed, r9:completed, r10:completed, r11:failed, r12:completed]
PASS session e2e is green
$ env PYTHONPATH=src python3 -m unittest tests.test_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
.....................
----------------------------------------------------------------------
Ran 21 tests in 13.097s

OK
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed

```
