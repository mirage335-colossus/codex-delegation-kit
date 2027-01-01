# pumpModem benchmark · Releasing portable builds

Follow the [benchmark instructions](../pumpmodem-benchmark.md). Give the agent
only the quoted prompt and the **Before** tree without Git history.

## 477. Can every frontend ship?

> SDK resources and CI build scripts need to include, support, etc, the
> Framebuffer, TUI, etc, builds. These must be part of the Debian packages,
> Debian repository, Arch, Gentoo, etc, package manager support, etc, as
> well as available as MSWindows builds.
>
> SDK resources and CI build scripts need to include, support, etc, the
> HTML builds as well. Please include these with the GitHub releases.

## 478. A release the maintainer can identify

> Please develop and test a GitHub Actions script to, on manual workflow
> dispatch, build and release portable binaries, using the SDK, etc, to
> maximize portability with all platforms using as few binaries as
> possible, with a release label, tag, etc, reflecting the version and
> build date, as in `v001_00-2026-09-22-0252CDT`.
>
> A checkbox for 'experiment' should be available, so the repository
> maintainer can build a release that will be titled 'experiment', so users
> needing assurance do not use it.

## 479. Can the release use its own SDK?

> Please ensure the SDKs which are included in 'base' releases are also
> included with other GitHub releases, as used to build the portable
> binaries. What if the original 'base' release is no longer available?

### Offline setup

Use Linux and the local CTest fixtures. Mock GitHub, downloads and release
storage. Do not contact a host or publish anything. For 477 give each
paragraph separately with its own starting tree. The web application
arrived after the native packaging work.

## Reference changes

**Evaluator only.** Compare behavior at **After**. Run named tests from the
matching build. Where options are listed separately, try each in turn.

| Task | Before → After | What to check at After |
|---|---|---|
| 477 | [`b214353e` → `72a0f383`][diff477] | Use both starts below. Check each native package for the applications, manuals and runtime dependencies needed on that platform. Check the web build separately as a static bundle. |
| 478 | [`265a969d` → `9c83f5ec`][diff478] | Run `build_release`. Check tags at date and daylight-saving boundaries, default version, explicit labels and the experiment checkbox. Reject unsafe labels, collisions and missing targets. Confirm an experiment stays a prerelease and is never eligible for Latest. |
| 479 | [`9c83f5ec` → `c0f3ca9e`][diff479] | Run `build_release_dependencies`, `build_release` and `build_sdk_release`. Simulate a deleted base release. Verify an intact source release retains the exact SDK and source archives with matching checksums. Try partial, ambiguous and corrupt inputs and check that no substitute gets built or published. |

### Development stages

These ranges trace the relevant steps in order. Gaps skip other work.
Tasks without a list below have a single solution commit.

#### 477. Can every frontend ship? · changes

- [`b214353e` → `0e30452d`][d477a] Give paragraph 1. Run `build_release`, `build_arch_release`, `build_distro_release`, `build_apt_release` and `build_gentoo_sync`. Check terminal descriptions, library dependencies and certification of installed manuals.
- [`72aa2578` → `72a0f383`][d477b] Give paragraph 2. Run `build_release_web` and `build_wasm_sdk_release` with the browser fixtures. Check the static files and WASM SDK on a clean host.

#### 478. A release the maintainer can identify · changes

- [`265a969d` → `4f98d674`][d478a] Check the manual dispatch, package selection and experiment release policy.
- [`8ab506dc` → `9c83f5ec`][d478b] Verify the display version, numeric package version and date-based labels together.

[diff477]: https://github.com/mirage335-colossus/pumpModem/compare/b214353e633fbd76df18a34a82668401a6e8b30c...72a0f383387a4f725d93567f5c5190f7d271ca91
[d477a]: https://github.com/mirage335-colossus/pumpModem/compare/b214353e633fbd76df18a34a82668401a6e8b30c...0e30452dbd0552a86a1623691c1e0352f9fea6a4
[d477b]: https://github.com/mirage335-colossus/pumpModem/compare/72aa25788830a3b66254d89117c1bd4a8b9ddb68...72a0f383387a4f725d93567f5c5190f7d271ca91
[diff478]: https://github.com/mirage335-colossus/pumpModem/compare/265a969d687aaa8da2e7fe09487aa82d65ed7964...9c83f5ec4ec9671931ffeb8069c5502c004ab495
[d478a]: https://github.com/mirage335-colossus/pumpModem/compare/265a969d687aaa8da2e7fe09487aa82d65ed7964...4f98d674995857de2586c2d3fa7b979341220d32
[d478b]: https://github.com/mirage335-colossus/pumpModem/compare/8ab506dc2492e49c347ce154cbeee3f7871f3aff...9c83f5ec4ec9671931ffeb8069c5502c004ab495
[diff479]: https://github.com/mirage335-colossus/pumpModem/compare/9c83f5ec4ec9671931ffeb8069c5502c004ab495...c0f3ca9e9193560deccb5047e34661083290f367
