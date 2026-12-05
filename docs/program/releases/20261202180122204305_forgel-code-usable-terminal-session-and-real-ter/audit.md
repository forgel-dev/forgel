# Release audit 20261202180122204305_forgel-code-usable-terminal-session-and-real-ter

- Round: 2
- Verdict: pass
- At: 2026-12-05T16:36:43+00:00

## Summary

The round-1 gap is closed: task 12 extends the real-terminal end-to-end gate with the two capabilities that were previously unverified (the detailed view of tool activity and in-place editing of the composed text), QA'd and reviewed green, with every earlier step kept. The owner's core defects (status reprints on scroll/selection/idle/resize, lost selection, ~0.5 s input lag) are delivered by tasks 7, 9, 11 on the append-only-journal rendering, answer constructs by task 8, and the full real-terminal gate (typing, command, scroll, select+copy, diff with confirmation, markdown/code, long output, multi-line, continuation, idle, resize, interrupt) by tasks 10 and 12 on Xvfb + real xterm with real X events and the terminal's own clipboard; only the external model answer is stubbed. The engine change (proposal protocol + step reporting) is narrowly scoped, fails safe, and is justified. The client carries the internal alpha 0.5.0-alpha.4 (final version correctly absent). One non-blocking attribution gap remains: the client repository's pre-release version handling is present in the change set but named by no release task. Coverage corrected accordingly.

## Findings

- [minor] [process_defect] code: The client repository's pre-release version-comparison change is present in the change set but is named by no release task's files_changed. — Have a task that covers and reviews the installation/engine-version compatibility record this change (with its acceptance) so the behaviour ships with reviewed attribution.
