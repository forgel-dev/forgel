# Task QA: Show a two-line live project, release and task block below the input window

- Task: `20261227174240_show-a-two-line-live-project-release-and`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 137
- Finished: 2026-12-27T21:05:06+00:00

## Checks

- environment e2e: fail (exit 137) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=startup_identity,screen_regions,work_state,work_movement,live_progress,live_activity,bounded_history,resize,resize_live,resize_cleanup python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
the watchdog stopped the command: The resize_live scenario has stalled for several minutes after its FAIL line: output and test_progress are frozen (no new lines, no test_finish, no process exits across all samples) while the whole tree merely repeats the same cycle — the runner sits ~99% in time.sleep while polling the X server, and the client endlessly re-renders a fixed-rate stream into xterm/Xvfb (megabytes of self-generated X traffic each sample) — so the wait has no condition that can become true and the run cannot finish on its own.

Diagnostics:
{
 "reason": "The resize_live scenario has stalled for several minutes after its FAIL line: output and test_progress are frozen (no new lines, no test_finish, no process exits across all samples) while the whole tree merely repeats the same cycle — the runner sits ~99% in time.sleep while polling the X server, and the client endlessly re-renders a fixed-rate stream into xterm/Xvfb (megabytes of self-generated X traffic each sample) — so the wait has no condition that can become true and the run cannot finish on its own.",
 "elapsed_seconds": 600.0,
 "pids": [
  3186,
  3189,
  5515,
  5517,
  5519
 ],
 "busy_process": {
  "pid": 3189,
  "state": "Ss",
  "cpu_delta": 2.57,
  "stack": "Analysis of sampling Python (pid 3189) every 1 millisecond\nProcess:         Python [3189]\nPath:            /usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python\nLoad Address:    0x10bbc9000\nIdentifier:      Python\nVersion:         ???\nCode Type:       X86-64\nPlatform:        macOS\nParent Process:  Python [3186]\nTarget Type:     live task\n\nDate/Time:       2026-12-28 00:02:08.234 +0300\nLaunch Time:     2026-12-27 23:52:08.103 +0300\nOS Version:      macOS 15.7.3 (24G419)\nReport Version:  7\nAnalysis Tool:   /usr/bin/sample\n\nPhysical footprint:         45.6M\nPhysical footprint (peak):  48.1M\nIdle exit:                  untracked\n----\n\nCall graph:\n    839 Thread_33258409   DispatchQueue_1: com.apple.main-thread  (serial)\n    + 839 start  (in dyld) + 3056  [0x7ff80954b530]\n    +   839 Py_BytesMain  (in Python) + 42  [0x10c367f3b]\n    +     839 pymain_main  (in Python) + 294  [0x10c367e88]\n    +       839 Py_RunMain  (in Python) + 1310  [0x10c367abc]\n    +         839 pymain_run_file  (in Python) + 85  [0x10c3682c4]\n    +           839 pymain_run_file_obj  (in Python) + 187  [0x10c368542]\n    +             839 _PyRun_AnyFileObject  (in Python) + 66  [0x10c338550]\n    +               839 _PyRun_SimpleFileObject  (in Python) + 271  [0x10c3388e8]\n    +                 839 pyrun_file  (in Python) + 141  [0x10c3391e2]\n    +                   839 run_mod  (in Python) + 152  [0x10c33a7f8]\n    +                     839 PyEval_EvalCode  (in Python) + 272  [0x10c2bb9bc]\n    +                       825 _PyEval_EvalFrameDefault  (in Python) + 19969  [0x10c2c0c39]\n    +                       ! 825 time_sleep  (in Python) + 218  [0x10c3db708]\n    +                       !   825 nanosleep  (in libsystem_c.dylib) + 199  [0x7ff80979e26d]\n    +                       !     825 __semwait_signal  (in libsystem_kernel.dylib) + 10  [0x7ff8098b15c2]\n    +                       10 _PyEval_EvalFrameDefault  (in Python) + 27207  [0x10c2c287f]\n    +                       ! 10 _PyObject_MakeTpCall  (in Python) + 125  [0x10c1825db]\n    +                       !   9 PyCFuncPtr_call  (in _ctypes.cpython-314-darwin.so) + 463  [0x10cfa1210]\n    +                       !   : 6 _ctypes_callproc  (in _ctypes.cpython-314-darwin.so) + 667  [0x10cfa3c5e]\n    +                       !   : | 5 ffi_call_int  (in libffi.dylib) + 837  [0x7ff81c75a64b]\n    +                       !   : | + 5 ffi_call_unix64  (in libffi.dylib) + 82  [0x7ff81c75acf2]\n    +                       !   : | +   2 XSync  (in libX11.6.dylib) + 71  [0x10df6d698]\n    +                       !   : | +   ! 1 _XReply  (in libX11.6.dylib) + 82  [0x10df70dff]\n    +                       !   : | +   ! : 1 _XSend  (in libX11.6.dylib) + 330  [0x10df704ca]\n    +                       !   : | +   ! :   1 xcb_writev  (in libxcb.1.dylib) + 68  [0x10ce2d23a]\n    +                       !   : | +   ! :     1 _xcb_out_send  (in libxcb.1.dylib) + 68  [0x10ce2d299]\n    +                       !   : | +   ! :       1 _xcb_conn_wait  (in libxcb.1.dylib) + 305  [0x10ce2c7f6]\n    +                       !   : | +   ! :         1 __select  (in libsystem_kernel.dylib) + 10  [0x7ff8098b79fe]\n    +                       !   : | +   ! 1 _XReply  (in libX11.6.dylib) + 219  [0x10df70e88]\n    +                       !   : | +   !   1 xcb_wait_for_reply  (in libxcb.1.dylib) + 103  [0x10ce2d4d7]\n    +                       !   : | +   !     1 wait_for_reply  (in libxcb.1.dylib) + 192  [0x10ce2d5ae]\n    +                       !   : | +   !       1 _xcb_conn_wait  (in libxcb.1.dylib) + 305  [0x10ce2c7f6]\n    +                       !   : | +   !         1 __select  (in libsystem_kernel.dylib) + 10  [0x7ff8098b79fe]\n    +                       !   : | +   1 XGetWindowProperty  (in libX11.6.dylib) + 139  [0x10df5abc1]\n    +                       !   : | +   ! 1 _XReply  (in libX11.6.dylib) + 219  [0x10df70e88]\n    +                       !   : | +   !   1 xcb_wait_for_reply  (in libxcb.1.dylib) + 103  [0x10ce2d4d7]\n    +                       !   : | +   !     1 wait_for_reply  (in libxcb.1.dylib) + 192  [0x10ce2d5ae]\n    +                       !   : | +   !       1 _xcb_conn_wait  (in libxcb.1.dylib) + 395  [0x10ce2c850]\n    +                       !   : | +   !         1 _xcb_in_read  (in libxcb.1.dylib) + 56  [0x10ce2dd7e]\n    +                       !   : | +   !           1 __recvfrom  (in libsystem_kernel.dylib) + 10  [0x7ff8098b225a]\n    +                       !   : | +   1 XPending  (in libX11.6.dylib) + 52  [0x10df64495]\n    +                       !   : | +   ! 1 _XEventsQueued  (in libX11.6.dylib) + 98  [0x10df70353]\n    +                       !   : | +   !   1 poll_for_response  (in libX11.6.dylib) + 34  [0x10df706b3]\n    +                       !   : | +   !     1 poll_for_event  (in libX11.6.dylib) + 58  [0x10df71247]\n    +                       !   : | +   !       1 poll_for_next_event  (in libxcb.1.dylib) + 78  [0x10ce2da3b]\n    +                       !   : | +   !         1 _xcb_in_read  (in libxcb.1.dylib) + 56  [0x10ce2dd7e]\n    +                       !   : | +   !           1 __recvfrom  (in libsystem_kernel.dylib) + 10  [0x7ff8098b225a]\n    +                       !   : | +   1 XTestFakeMotionEvent  (in libXtst.6.dylib) + 35  [0x10cc34cec]\n    +                       !   : | +     1 find_display  (in libXtst.6.dylib) + 27  [0x10cc34a03]\n    +                       !   : | +       1 XextFindDisplay  (in libXext.6.dylib) + 0  [0x10cc635f4]\n    +                       !   : | 1 __chkstk_darwin  (in libffi.dylib) + 1  [0x7ff81c759a11]\n    +                       !   : 2 _ctypes_callproc  (in _ctypes.cpython-314-darwin.so) + 1455  [0x10cfa3f72]\n    +                       !   : | 2 _PyThreadState_Attach  (in Python) + 55  [0x10c337a69]\n    +                       !   : |   2 take_gil  (in Python) + 403  [0x10c30a885]\n    +                       !   : |     2 _pthread_cond_wait  (in libsystem_pthread.dylib) + 988  [0x7ff8098f12ae]\n    +                       !   : |       2 __psynch_cvwait  (in libsystem_kernel.dylib) + 10  [0x7ff8098b16f6]\n    +                       !   : 1 _ctypes_callproc  (in _ctypes.cpython-314-darwin.so) + 292  [0x10cfa3ae7]\n    +                       !   :   1 PyObject_CallOneArg  (in Python) + 122  [0x10c183399]\n    +                       !   1 wrapperdescr_call  (in Python) + 562  [0x10c191b18]\n    +                       !     1 wrap_setattr  (in Python) + 100  [0x10c22de89]\n    +                       !       1 _PyObject_GenericSetAttrWithDict  (in Python) + 140  [0x10c1f5d7c]\n    +                       3 _PyEval_EvalFrameDefault  (in Python) + 21324,47388,...  [0x10c2c1184,0x10c2c7754,...]\n    +                       1 _PyEval_EvalFrameDefault  (in Python) + 27993  [0x10c2c2b91]\n    +                         1 _PyFrame_PushUnchecked  (in Python) + 63  [0x10c2cbb9e]\n    839 Thread_33258681: forgel-write-log\n    + 839 thread_start  (in libsystem_pthread.dylib) + 15  [0x7ff8098ec857]\n    +   839 _pthread_start  (in libsystem_pthread.dylib) + 115  [0x7ff8098f0e05]\n    +     839 pythread_wrapper  (in Python) + 43  [0x10c356a11]\n    +       839 thread_run  (in Python) + 127  [0x10c3d8fae]\n    +         839 _PyObject_VectorcallPrepend  (in Python) + 335  [0x10c184959]\n    +           839 _PyEval_Vector  (in Python) + 252  [0x10c2bbb8a]\n    +             839 _PyEval_EvalFrameDefault  (in Python) + 12756  [0x10c2bf00c]\n    +               839 PyObject_Vectorcall  (in Python) + 74  [0x10c1830e1]\n    +                 839 context_run  (in Python) + 121  [0x10c2ee73f]\n    +                   839 _PyObject_VectorcallPrepend  (in Python) + 335  [0x10c184959]\n    +                     839 _PyEval_Vector  (in Python) + 252  [0x10c2bbb8a]\n    +                       839 _PyEval_EvalFrameDefault  (in Python) + 13855  [0x10c2bf457]\n    +                         839 _PyObject_VectorcallPrepend  (in Python) + 335  [0x10c184959]\n    +                           839"
 },
 "process_tree": "{\"root\":3186,\"samples\":[{\"at\":482.5,\"output\":38264,\"processes\":{\"3186\":{\"ppid\":49497,\"state\":\"Ss\",\"cpu\":0.53,\"elapsed\":\"08:02\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests\",\"new\":false,\"cpu_delta\":0.03},\"3189\":{\"ppid\":3186,\"state\":\"Ss\",\"cpu\":35.56,\"elapsed\":\"08:02\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python tests/e2e/run_client_terminal_e2e.py\",\"bytes_sent\":482052,\"bytes_received\":4078912,\"connections\":1,\"new\":false,\"cpu_delta\":2.48,\"net_tx_delta\":41400,\"net_rx_delta\":434288},\"5517\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":1.21,\"elapsed\":\"05:44\",\"command\":\"xterm -display :1702 -geometry 100x30 -xrm XTerm*VT100.Translations: #override \\\\n Shift Ctrl <Key>c: copy-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>v: insert-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>F5: \",\"bytes_sent\":11924524,\"bytes_received\":8094184,\"connections\":1,\"new\":false,\"cpu_delta\":0.11,\"net_tx_delta\":1772224,\"net_rx_delta\":144880},\"5519\":{\"ppid\":5517,\"state\":\"Ss+\",\"cpu\":2.17,\"elapsed\":\"05:44\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfp\",\"bytes_sent\":191,\"bytes_received\":1934384,\"connections\":1,\"new\":false,\"cpu_delta\":0.18,\"net_tx_delta\":0,\"net_rx_delta\":171708},\"5515\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":1.98,\"elapsed\":\"05:44\",\"command\":\"Xvfb :1702 -screen 0 1280x960x24\",\"bytes_sent\":5084560,\"bytes_received\":26623664,\"connections\":4,\"new\":false,\"cpu_delta\":0.18,\"net_tx_delta\":203976,\"net_rx_delta\":3780824}},\"output_delta\":0,\"exited\":[]},{\"at\":512.6,\"output\":38264,\"processes\":{\"3186\":{\"ppid\":49497,\"state\":\"Ss\",\"cpu\":0.56,\"elapsed\":\"08:32\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests\",\"new\":false,\"cpu_delta\":0.03},\"3189\":{\"ppid\":3186,\"state\":\"Rs\",\"cpu\":38.11,\"elapsed\":\"08:32\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python tests/e2e/run_client_terminal_e2e.py\",\"bytes_sent\":523332,\"bytes_received\":4541840,\"connections\":1,\"new\":false,\"cpu_delta\":2.55,\"net_tx_delta\":41280,\"net_rx_delta\":462928},\"5517\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":1.33,\"elapsed\":\"06:14\",\"command\":\"xterm -display :1702 -geometry 100x30 -xrm XTerm*VT100.Translations: #override \\\\n Shift Ctrl <Key>c: copy-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>v: insert-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>F5: \",\"bytes_sent\":14216272,\"bytes_received\":8237992,\"connections\":1,\"new\":false,\"cpu_delta\":0.12,\"net_tx_delta\":2291748,\"net_rx_delta\":143808},\"5519\":{\"ppid\":5517,\"state\":\"Ss+\",\"cpu\":2.35,\"elapsed\":\"06:14\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfp\",\"bytes_sent\":191,\"bytes_received\":2105644,\"connections\":1,\"new\":false,\"cpu_delta\":0.18,\"net_tx_delta\":0,\"net_rx_delta\":171260},\"5515\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":2.19,\"elapsed\":\"06:14\",\"command\":\"Xvfb :1702 -screen 0 1280x960x24\",\"bytes_sent\":5302608,\"bytes_received\":31442576,\"connections\":4,\"new\":false,\"cpu_delta\":0.21,\"net_tx_delta\":218048,\"net_rx_delta\":4818912}},\"output_delta\":0,\"exited\":[]},{\"at\":542.8,\"output\":38264,\"processes\":{\"3186\":{\"ppid\":49497,\"state\":\"Ss\",\"cpu\":0.58,\"elapsed\":\"09:02\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests\",\"new\":false,\"cpu_delta\":0.02},\"3189\":{\"ppid\":3186,\"state\":\"Ss\",\"cpu\":40.57,\"elapsed\":\"09:02\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python tests/e2e/run_client_terminal_e2e.py\",\"bytes_sent\":565540,\"bytes_received\":4931904,\"connections\":1,\"new\":false,\"cpu_delta\":2.46,\"net_tx_delta\":42208,\"net_rx_delta\":390064},\"5517\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":1.43,\"elapsed\":\"06:44\",\"command\":\"xterm -display :1702 -geometry 100x30 -xrm XTerm*VT100.Translations: #override \\\\n Shift Ctrl <Key>c: copy-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>v: insert-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>F5: \",\"bytes_sent\":15130228,\"bytes_received\":8385960,\"connections\":1,\"new\":false,\"cpu_delta\":0.1,\"net_tx_delta\":913956,\"net_rx_delta\":147968},\"5519\":{\"ppid\":5517,\"state\":\"Ss+\",\"cpu\":2.53,\"elapsed\":\"06:44\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfp\",\"bytes_sent\":191,\"bytes_received\":2276972,\"connections\":1,\"new\":false,\"cpu_delta\":0.18,\"net_tx_delta\":0,\"net_rx_delta\":171328},\"5515\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":2.34,\"elapsed\":\"06:44\",\"command\":\"Xvfb :1702 -screen 0 1280x960x24\",\"bytes_sent\":5484360,\"bytes_received\":33510624,\"connections\":4,\"new\":false,\"cpu_delta\":0.15,\"net_tx_delta\":181752,\"net_rx_delta\":2068048}},\"output_delta\":0,\"exited\":[]},{\"at\":572.9,\"output\":38264,\"processes\":{\"3186\":{\"ppid\":49497,\"state\":\"Ss\",\"cpu\":0.61,\"elapsed\":\"09:32\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests\",\"new\":false,\"cpu_delta\":0.03},\"3189\":{\"ppid\":3186,\"state\":\"Ss\",\"cpu\":43.14,\"elapsed\":\"09:32\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python tests/e2e/run_client_terminal_e2e.py\",\"bytes_sent\":607028,\"bytes_received\":5352464,\"connections\":1,\"new\":false,\"cpu_delta\":2.57,\"net_tx_delta\":41488,\"net_rx_delta\":420560},\"5517\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":1.53,\"elapsed\":\"07:14\",\"command\":\"xterm -display :1702 -geometry 100x30 -xrm XTerm*VT100.Translations: #override \\\\n Shift Ctrl <Key>c: copy-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>v: insert-selection(CLIPBOARD) \\\\n Shift Ctrl <Key>F5: \",\"bytes_sent\":16573020,\"bytes_received\":8531032,\"connections\":1,\"new\":false,\"cpu_delta\":0.1,\"net_tx_delta\":1442792,\"net_rx_delta\":145072},\"5519\":{\"ppid\":5517,\"state\":\"Ss+\",\"cpu\":2.7,\"elapsed\":\"07:14\",\"command\":\"/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfp\",\"bytes_sent\":191,\"bytes_received\":2448300,\"connections\":1,\"new\":false,\"cpu_delta\":0.17,\"net_tx_delta\":0,\"net_rx_delta\":171328},\"5515\":{\"ppid\":3189,\"state\":\"Ss\",\"cpu\":2.52,\"elapsed\":\"07:14\",\"command\":\"Xvfb :1702 -screen 0 1280x960x24\",\"bytes_sent\":5681424,\"bytes_received\":36633064,\"connections\":4,\"new\":false,\"cpu_delta\":0.18,\"net_tx_delta\":197064,\"net_rx_delta\":3122440}},\"output_delta\":0,\"exited\":[]}]}"
}

=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2/client/bin/forgel-code, which reports forgel-code 0.16.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.16.0-alpha.1' and the engine running in this stack reports '0.24.0-alpha.2']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-5fea47a6", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-5fea47a6) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-5fea47a6", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-5fea47a6', expected 'terminal-e2e-5fea47a6']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [on', 'text': 'Daemon is running (pid 3358, engine 0.24.0-alpha.2). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 3358, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 3358, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::startup_identity ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::startup_identity", "type": "test_start"}
PASS startup_identity: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running]
PASS startup identity: the first screen shows a text-art logo of at least two rows above both versions [──────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running; the logo rows it shows are ' .' | ' / \\' | ' / . \\' | ' / / \\ \\' | ' /_/ \\_\\']
PASS startup identity: the version beside the client's label is the installed client's version [the screen labels the client version '0.16.0-alpha.1'; the installed client of this run reports '0.16.0-alpha.1' as its own version]
PASS startup identity: the version beside the engine's label is the running engine's version [the screen labels the engine version '0.24.0-alpha.2'; the engine running in this stack reports '0.24.0-alpha.2' as its own version]
PASS startup identity: a selection over the startup identity block stays put and copies it [a real pointer drag from row 0 to row 7 selected '. / \\ / . \\ / / \\ \\ /_/ \\_\\ Forgel Code 0.16.0-alpha.1 Engine 0.24.0-alpha.2'; after the release the terminal owned the selection: True; after the pointer moved it still held it unchanged: True; the copy holds '. / \\ / . \\ / / \\ \\ /_/ \\_\\ Forgel Code 0.16.0-alpha.1 Engine 0.24.0-alpha.2'; the screen was unchanged afterwards: True]
PASS startup_identity: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS startup_identity: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 3391, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 3391, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 3391, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS startup_identity: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS startup_identity: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1692; still running: none]
SCENARIO run_client_terminal_e2e.py::startup_identity ... passed in 7.725s
FORGEL_TEST_EVENT {"duration": 7.724676, "status": "passed", "test": "run_client_terminal_e2e.py::startup_identity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::screen_regions", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::screen_regions ... started
PASS screen_regions: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS screen regions: the current project, the task list, the current work and the input window are identified on the live screen [260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite; current work -> 10: state: ready for the next message | 11: release: unknown; input window -> 14: ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ | 15: │ forgel> │ | 16: └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS screen regions: the four regions are drawn in colours that differ from one another [────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running; the colour observed for each region: current project at row(s) 9, 17 -> #cdcd00; task list at row(s) 12, 13 -> #00cd00; current work at row(s) 10, 11 -> #cd00cd; input window at row(s) 14, 15, 16 -> #00cdcd]
PASS screen regions: the input window is enclosed by a visible border [ · no release under way task: 20260101000104_tern-task tern · stage: running; the input window is drawn as the top edge '┌──────────────────────────────────────────────────────────────────────────────────────────────────┐', the side rows '│ forgel> │' and the bottom edge '└──────────────────────────────────────────────────────────────────────────────────────────────────┘' around the text at row 15]
PASS screen regions: a selection crossing a section border stays put and copies it [────────────────────────────────────────────────────────┐ │ forgel>'; after the release the terminal owned the selection: True and still held it after the pointer moved: True; the copy holds 'completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel>']
PASS screen_regions: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS screen_regions: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 3557, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 3557, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 3557, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS screen_regions: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS screen_regions: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1693; still running: none]
SCENARIO run_client_terminal_e2e.py::screen_regions ... passed in 6.819s
SCENARIO run_client_terminal_e2e.py::work_state ... started
FORGEL_TEST_EVENT {"duration": 6.818818, "status": "passed", "test": "run_client_terminal_e2e.py::screen_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_state", "type": "test_start"}
PASS work_state: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work state: the selected project's work is drawn in an area of at most two rows [expected the work of 'terminal e2e' in no more than two rows above the input line; the terminal drew 2 row(s) naming a task of a fixture project, above the input line: True: 12: in progress: 20260101000104_tern-task tern | 13: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the area names the task in progress, the last completed task and the next queued task with their counts [expected kite, tern, wren, with 3 completed and 3 still queued; the area names kite, tern, wren and states the numbers 20260101000103, 20260101000104, 20260101000105, 3: 12: in progress: 20260101000104_tern-task tern | 13: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the project's completed tasks are not printed as one continuous list [expected no listing of the finished tasks on the first screen; the screen names the tasks kite, tern, wren in 2 row(s) and names no task outside the area: 12: in progress: 20260101000104_tern-task tern | 13: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: a selection over the area stays put and copies it [l pointer drag over the area selected the tasks kite, tern, wren; after the pointer moved over the screen the terminal still owned the selection: True and it still held it unchanged; the copy holds 'p folder) state: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite']
PASS work_state: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_state: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 3614, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 3614, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 3614, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_state: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_state: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1694; still running: none]
SCENARIO run_client_terminal_e2e.py::work_state ... passed in 6.596s
SCENARIO run_client_terminal_e2e.py::work_movement ... started
FORGEL_TEST_EVENT {"duration": 6.596129, "status": "passed", "test": "run_client_terminal_e2e.py::work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_movement", "type": "test_start"}
PASS work_movement: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work movement: the message sent while the session stayed open is answered within its limit [2, next: 20260101000106_lark-task lark … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000105_kite-task kite · stage: running]
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 20: in progress: 20260101000105_kite-task kite | 21: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-3, -2] before the work moved and [-4, -3] after it, and the screen names the tasks kite, lark, tern: 20: in progress: 20260101000105_kite-task kite | 21: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work_movement: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_movement: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 3776, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 3776, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 3776, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_movement: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_movement: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1695; still running: none]
FORGEL_TEST_EVENT {"duration": 7.87523, "status": "passed", "test": "run_client_terminal_e2e.py::work_movement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::live_progress", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::work_movement ... passed in 7.875s
SCENARIO run_client_terminal_e2e.py::live_progress ... started
PASS live_progress: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS live progress: sending a task shows the work in progress while the engine works [t action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260101000000000000_live-progress · tasks: 3 of 7 finish… task: 20260101000104_tern-task tern · stage: running]
PASS live progress: the work shown keeps moving while the engine works [ finished and the next queued task started while the request was still running; expected kite, lark, tern with the numbers 2, 4; the area names kite, lark, tern and states 2, 20260101000104, 20260101000105, 20260101000106, 4: 21: in progress: 20260101000105_kite-task kite · release stage: running | 22: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS live progress: the session settles on the answer once the work ends [t: 20260101000106_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260101000000000000_live-progress · tasks: 4 of 7 finish… task: 20260101000105_kite-task kite · stage: running]
PASS live progress: the visible progress names the release the engine is running with its current stage [t: 20260101000106_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260101000000000000_live-progress · tasks: 4 of 7 finish… task: 20260101000105_kite-task kite · stage: running]
PASS live progress: the running work stays in one compact area that moved in place [expected the work in no more than two rows, drawn as one block, in the place it held before the work moved; the rows naming a task sit at [-3, -2], they sat at [-3, -2], and the area holds: 23: in progress: 20260101000105_kite-task kite | 24: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS live progress: the release stage named follows the release while it runs [t: 20260101000106_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260101000000000000_live-progress · tasks: 4 of 7 finish… task: 20260101000105_kite-task kite · stage: running]
PASS live_progress: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS live_progress: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 3950, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 3950, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 3950, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS live_progress: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS live_progress: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1696; still running: none]
SCENARIO run_client_terminal_e2e.py::live_progress ... passed in 29.307s
FORGEL_TEST_EVENT {"duration": 29.30671, "status": "passed", "test": "run_client_terminal_e2e.py::live_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::live_activity", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::live_activity ... started
PASS live_activity: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS live activity: the concrete work actions and their results are shown as the request runs [0105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260102000000000001_activity-release · tasks: 4 of 8 fin… task: 20260102000004_checks-task the checks task · stage: running]
PASS live activity: the actions arrive successively over time rather than in one block at the end [0105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260102000000000001_activity-release · tasks: 4 of 8 fin… task: 20260102000004_checks-task the checks task · stage: running]
PASS live activity: a task status change is shown without the owner asking [0105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260102000000000001_activity-release · tasks: 4 of 8 fin… task: 20260102000004_checks-task the checks task · stage: running]
PASS live activity: a release stage transition is shown without the owner asking [0105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260102000000000001_activity-release · tasks: 4 of 8 fin… task: 20260102000004_checks-task the checks task · stage: running]
PASS live activity: the task status change and release stage transition appeared while the request was in flight [activity release: running → finalizing done | ▸ release stage: running | ▸ release stage: finalizing | in progress: 20260102000004_checks-task the checks task · release stage: finalizing | • release stage the live activity release: running → finalizing done | ▸ release stage: running | ▸ release stage: finalizing | in progress: 20260102000004_checks-task the checks task · release stage: finalizing]
PASS live activity: running the verification checks is shown as an action with its result [0105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260102000000000001_activity-release · tasks: 4 of 8 fin… task: 20260102000004_checks-task the checks task · stage: running]
PASS live activity: editing the project is shown as a change and its result applies on the owner's decision [0105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · release: 20260102000000000001_activity-release · tasks: 4 of 8 fin… task: 20260102000004_checks-task the checks task · stage: running]
PASS live_activity: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS live_activity: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [d': 4298, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 4298, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 4298, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 4298, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS live_activity: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS live_activity: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1697, :1698; still running: none]
SCENARIO run_client_terminal_e2e.py::live_activity ... passed in 27.550s
FORGEL_TEST_EVENT {"duration": 27.550285, "status": "passed", "test": "run_client_terminal_e2e.py::live_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::bounded_history", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::bounded_history ... started
PASS bounded_history: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS bounded history: a long stored history opens with a bounded visible history that does not fill the terminal [: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running]
FAIL bounded history: the startup screen still shows the logo, both versions, the distinct coloured regions and a single input border [: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running]
PASS bounded_history: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS bounded_history: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [d': 4772, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 4772, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 4772, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 4772, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS bounded_history: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS bounded_history: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1699, :1700; still running: none]
SCENARIO run_client_terminal_e2e.py::bounded_history ... failed in 31.760s
FORGEL_TEST_EVENT {"duration": 31.760327, "status": "failed", "test": "run_client_terminal_e2e.py::bounded_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::resize", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::resize ... started
PASS resize: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS resize: the session stays readable in the resized window [e: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 2026010… ┌─────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └─────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running]
PASS resize: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS resize: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 5346, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 5346, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 5346, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS resize: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS resize: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :1701; still running: none]
SCENARIO run_client_terminal_e2e.py::resize ... passed in 9.077s
SCENARIO run_client_terminal_e2e.py::resize_live ... started
FORGEL_TEST_EVENT {"duration": 9.076798, "status": "passed", "test": "run_client_terminal_e2e.py::resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::resize_live", "type": "test_start"}
PASS resize_live: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-vm8nfpf2 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
FAIL resize live: repeated resizes while the input area holds text leave exactly one clean input frame and keep the input [-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> This text must survive the resize. │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal-e2e-5fea47a6 · no release under way task: 20260101000104_tern-task tern · stage: running]
FORGEL_TEST_EVENT {"duration": 528.027067, "status": "terminated", "test": "run_client_terminal_e2e.py::resize_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"failed": 1, "passed": 7, "skipped": 0, "status": "terminated", "terminated": 1, "type": "summary"}
$ python3 -m unittest tests.test_work_block tests.test_screen tests.test_regions tests.test_resize_redraw tests.test_work_section tests.test_live_work tests.test_live_activity tests.test_in_flight_indicator tests.test_prompt_echo tests.test_startup_history tests.test_work_as_it_moves tests.test_slash
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped (0.000s)
running tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own
FORGEL_TEST_EVENT {"duration": 0.00032, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own (0.000s)
running tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window
FORGEL_TEST_EVENT {"duration": 0.000319, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000258, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window (0.000s)
running tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size
passed tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size (0.001s)
running tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart
FORGEL_TEST_EVENT {"duration": 0.001319, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such
FORGEL_TEST_EVENT {"duration": 0.000196, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated
passed tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated (0.000s)
running tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named
passed tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named (0.000s)
running tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays
passed tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_start"}
running tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines
passed tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts
passed tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts (0.000s)
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing
passed tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing (0.001s)
running tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place
FORGEL_TEST_EVENT {"duration": 0.000746, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_start"}
passed tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place (0.001s)
running tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update
FORGEL_TEST_EVENT {"duration": 0.000678, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_start"}
passed tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update (0.001s)
running tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is
FORGEL_TEST_EVENT {"duration": 0.000638, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071595, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays
passed tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063422, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block
passed tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065335, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner
passed tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner (0.063s)
running tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task
FORGEL_TEST_EVENT {"duration": 0.063085, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task (0.059s)
running tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project
FORGEL_TEST_EVENT {"duration": 0.059145, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061103, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_start"}
running tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight
passed tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000208, "status": "passed", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_finish"}
running tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000167, "status": "passed", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_start"}
running tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail
passed tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail (0.001s)
running tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input
FORGEL_TEST_EVENT {"duration": 0.000529, "status": "passed", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input (0.000s)
running tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written (0.000s)
running tests.test_screen.CompositionTest.test_the_four_regions_are_separate
FORGEL_TEST_EVENT {"duration": 0.000227, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_four_regions_are_separate (0.000s)
running tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position
passed tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000222, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00016, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_start"}
running tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice
passed tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice (0.000s)
running tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order
passed tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000551, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000599, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000244, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000243, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal
passed tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000409, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again
passed tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00024, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it
passed tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000476, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000281, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame
passed tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000206, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed
passed tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed (0.000s)
running tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame
passed tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000544, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour
passed tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour
passed tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000194, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00034, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour
passed tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours
passed tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000154, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000965, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width (0.001s)
running tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.000717, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000502, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000479, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_finish"}
passed tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame
passed tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame (0.000s)
running tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize
passed tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001485, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000728, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001027, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000999, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000984, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000712, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001139, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000891, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000684, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00107, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width
passed tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000935, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_finish"}
running tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.0009, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_start"}
running tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block
passed tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003205, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_start"}
running tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window
passed tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001956, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000455, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00066, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001316, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001369, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000823, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000948, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_start"}
running tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame
passed tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006539, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_start"}
running tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum
passed tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum (0.001s)
running tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen
FORGEL_TEST_EVENT {"duration": 0.001449, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen (0.002s)
running tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again
FORGEL_TEST_EVENT {"duration": 0.002286, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again (0.001s)
running tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback
FORGEL_TEST_EVENT {"duration": 0.000687, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback (0.001s)
running tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable
FORGEL_TEST_EVENT {"duration": 0.001472, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable (0.005s)
running tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue
FORGEL_TEST_EVENT {"duration": 0.004603, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue (0.001s)
running tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal
FORGEL_TEST_EVENT {"duration": 0.001313, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal (0.002s)
running tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text
FORGEL_TEST_EVENT {"duration": 0.00163, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text (0.003s)
running tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing
FORGEL_TEST_EVENT {"duration": 0.002931, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing (0.002s)
running tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window
FORGEL_TEST_EVENT {"duration": 0.002347, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011147, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize
passed tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002295, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window
passed tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window (0.002s)
running tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.001675, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen (0.004s)
running tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside
FORGEL_TEST_EVENT {"duration": 0.003955, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside (0.002s)
running tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.001699, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00314, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text
passed tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text (0.001s)
running tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly
FORGEL_TEST_EVENT {"duration": 0.000802, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001773, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it
FORGEL_TEST_EVENT {"duration": 0.000775, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_finish"}
passed tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_start"}
running tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such
passed tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000799, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_finish"}
running tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_start"}
passed tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again (0.001s)
running tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.000604, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.069s)
running tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
FORGEL_TEST_EVENT {"duration": 0.068906, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (0.059s)
running tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were
FORGEL_TEST_EVENT {"duration": 0.059112, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were (0.059s)
FORGEL_TEST_EVENT {"duration": 0.0592, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_start"}
running tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place
passed tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064068, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one
passed tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one (0.053s)
running tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one
FORGEL_TEST_EVENT {"duration": 0.05311, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065913, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053168, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053082, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_finish"}
running tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state (0.058s)
running tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past
FORGEL_TEST_EVENT {"duration": 0.05846, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053095, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero
passed tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060721, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown
passed tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown (0.060s)
running tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work
FORGEL_TEST_EVENT {"duration": 0.05953, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064188, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work
passed tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071955, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061644, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059728, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays
passed tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075368, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept
passed tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059299, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives
passed tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057596, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives
passed tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060232, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work
passed tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059849, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block
passed tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053785, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it
passed tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000227, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry
passed tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry (0.000s)
running tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts
FORGEL_TEST_EVENT {"duration": 0.000236, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_start"}
passed tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts (0.000s)
running tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state
passed tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state (0.000s)
running tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named
passed tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero
passed tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero (0.000s)
running tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part
passed tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows
passed tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size
passed tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000786, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000205, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000565, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000532, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_finish"}
running tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.471s)
FORGEL_TEST_EVENT {"duration": 2.470522, "status": "passed", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
running tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
passed tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.475s)
FORGEL_TEST_EVENT {"duration": 2.474678, "status": "passed", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
passed tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.469s)
FORGEL_TEST_EVENT {"duration": 2.469328, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
passed tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.271s)
FORGEL_TEST_EVENT {"duration": 1.270636, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.477s)
FORGEL_TEST_EVENT {"duration": 2.477207, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.477s)
FORGEL_TEST_EVENT {"duration": 2.476998, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.480s)
FORGEL_TEST_EVENT {"duration": 2.479603, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
passed tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.478s)
running tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
FORGEL_TEST_EVENT {"duration": 2.478337, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.477s)
FORGEL_TEST_EVENT {"duration": 2.477083, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
running tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
FORGEL_TEST_EVENT {"duration": 0.000251, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
passed tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
passed tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.490s)
running tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
FORGEL_TEST_EVENT {"duration": 2.490428, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.695s)
running tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
FORGEL_TEST_EVENT {"duration": 3.695146, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.277s)
running tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
FORGEL_TEST_EVENT {"duration": 1.277015, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (20.374s)
FORGEL_TEST_EVENT {"duration": 20.374094, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
passed tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.481s)
FORGEL_TEST_EVENT {"duration": 2.481303, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.471s)
FORGEL_TEST_EVENT {"duration": 2.471417, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.069s)
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.069362, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064664, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.071s)
FORGEL_TEST_EVENT {"duration": 0.07128, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080946, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.623s)
FORGEL_TEST_EVENT {"duration": 2.62254, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.499s)
FORGEL_TEST_EVENT {"duration": 2.499433, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_start"}
running tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean
passed tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean (1.678s)
FORGEL_TEST_EVENT {"duration": 1.678421, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_start"}
running tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown
passed tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown (4.086s)
FORGEL_TEST_EVENT {"duration": 4.086185, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_finish"}
running tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_start"}
passed tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row (0.003s)
running tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action
FORGEL_TEST_EVENT {"duration": 0.002548, "status": "passed", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_start"}
passed tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action (0.474s)
FORGEL_TEST_EVENT {"duration": 0.473731, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_finish"}
running tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_start"}
passed tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place (1.588s)
FORGEL_TEST_EVENT {"duration": 1.587989, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator
passed tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094464, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator
passed tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator (0.685s)
FORGEL_TEST_EVENT {"duration": 0.68474, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves
passed tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves (1.079s)
FORGEL_TEST_EVENT {"duration": 1.079185, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view
passed tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005397, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order
passed tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001976, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports
passed tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001972, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004118, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00174, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order
passed tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002226, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once
passed tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once (0.005s)
running tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed
FORGEL_TEST_EVENT {"duration": 0.004679, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003995, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again
passed tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002654, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once
passed tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once (0.002s)
running tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read
FORGEL_TEST_EVENT {"duration": 0.001662, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002451, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_start"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard (2.096s)
FORGEL_TEST_EVENT {"duration": 2.095768, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_start"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole (4.102s)
FORGEL_TEST_EVENT {"duration": 4.102401, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input (0.104s)
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow
FORGEL_TEST_EVENT {"duration": 0.103603, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow (8.090s)
FORGEL_TEST_EVENT {"duration": 8.089681, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full
passed tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full (0.009s)
running tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.008793, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00811, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole
passed tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole (0.066s)
running tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history
FORGEL_TEST_EVENT {"duration": 0.065782, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history (0.060s)
running tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion
FORGEL_TEST_EVENT {"duration": 0.060189, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007309, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen
passed tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen (0.007s)
running tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.00713, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_start"}
passed tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal (0.988s)
FORGEL_TEST_EVENT {"duration": 0.987934, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_finish"}
running tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_start"}
passed tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal (1.559s)
FORGEL_TEST_EVENT {"duration": 1.558811, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_finish"}
running tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_start"}
passed tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005878, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_start"}
running tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions
passed tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008248, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_finish"}
running tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
passed tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.359s)
FORGEL_TEST_EVENT {"duration": 0.359388, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
running tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
passed tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.372s)
FORGEL_TEST_EVENT {"duration": 0.371642, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.068s)
FORGEL_TEST_EVENT {"duration": 0.06825, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066265, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071055, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065501, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
passed tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067072, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064882, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
passed tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.064s)
FORGEL_TEST_EVENT {"duration": 0.06447, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075699, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065953, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06533, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064863, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081382, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (0.960s)
FORGEL_TEST_EVENT {"duration": 0.959686, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (3.806s)
FORGEL_TEST_EVENT {"duration": 3.806102, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (0.988s)
FORGEL_TEST_EVENT {"duration": 0.987974, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (0.815s)
FORGEL_TEST_EVENT {"duration": 0.814892, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (0.982s)
FORGEL_TEST_EVENT {"duration": 0.981755, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (1.866s)
FORGEL_TEST_EVENT {"duration": 1.866379, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (1.867s)
FORGEL_TEST_EVENT {"duration": 1.866754, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (2.626s)
FORGEL_TEST_EVENT {"duration": 2.626479, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (9.258s)
FORGEL_TEST_EVENT {"duration": 9.258068, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
running tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
FORGEL_TEST_EVENT {"duration": 0.000597, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.001s)
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
FORGEL_TEST_EVENT {"duration": 0.000748, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.000s)
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
FORGEL_TEST_EVENT {"duration": 0.000493, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00027, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053474, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090673, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053753, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069547, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.213s)
FORGEL_TEST_EVENT {"duration": 0.212988, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066655, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051915, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053566, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052454, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052342, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052888, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054356, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068997, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098149, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052249, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052848, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 258 tests in 113.796s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 258, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
