# pumpModem benchmark · Local builds

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.
These prompts are [reconstructed briefs](../pumpmodem-benchmark.md#historical-prompts).

## 413. Choosing how much to compile at once

> Please improve compile speed. Some of the machines available have a lot of
> hardware threads but very little RAM per thread. The defaults should also
> be reasonable when building in a container or continuing to use the
> desktop.

## 414. Calling build.sh from elsewhere

> Please check how portable build.sh actually is. Try running it through a
> symlink from outside the source directory. SDK and build directory names
> will not always be simple, and the user’s shell may not be Bash.

## 415. Which build produced the report?

> The virtual transceiver bug report seems to be from a version before the
> change just tested. A fresh build every time should not be necessary.
> Please make sure the version reported is actually useful.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 413 | [`c74ad3c5` → `db31ad1b`][diff413] | Run `ctest -R '^(build_capacity\|build_wrapper)$'`. Compare CPU affinity and parent quotas with available memory. Try an exhausted parent, an unreadable probe and an explicit job count. Check that compilation can continue and that test concurrency stays independent. |
| 414 | [`2bbd92c6` → `a5122506`][diff414] | Run `python3 tests/manual_shell_compatibility.py` and `python3 tests/test_build_wrapper.py`. Repeat with `DATAPUMP_TEST_SHELL` set to a second available POSIX shell. Check relative directories, paths with spaces or a leading dash, symlink targets and compiler arguments containing tabs. |
| 415 | [`3c110e6d` → `72cd7979`][diff415] | Run `python3 tests/test_build_wrapper.py BuildInfoTests`. In the temporary Git fixture, compare an unchanged rebuild, a local edit and a new commit without reconfiguring. Check the runtime revision, configuration record, missing Git information and modification times of unrelated objects. |

[diff413]: https://github.com/mirage335-colossus/pumpModem/compare/c74ad3c5d903e8c0849ac288045ac2556966b09a...db31ad1b3109c0d7c9a1b87c0db9ab4d3093ce02
[diff414]: https://github.com/mirage335-colossus/pumpModem/compare/2bbd92c63e22490e7708c6bc3d878eb4d1fe09e7...a5122506ddc111b598a9198603737e37e2b7bbab
[diff415]: https://github.com/mirage335-colossus/pumpModem/compare/3c110e6dd96db4cedd0d0308411a3a10f552463f...72cd797928b8f2d87837dbe881baa528e02449ef
