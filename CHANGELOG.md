## 0.6.13 - Endstone 0.11.19 / Bedrock 26.71

- Rebuild the inspector bundle against the 0.11.19 SDK and check that the native adapter rejects 0.11.18 even on the same Bedrock server.
- The Linux bundle passed startup, block, container, item and bundle writes, restart persistence and clean shutdown. Portable C++ and Python tests passed on Linux and Windows.

## 0.6.12 - Endstone 0.11.18 / Bedrock 26.71

- Update exact native addresses, instruction fingerprints and runtime guards for BDS 1.26.71.1.
- Native builds and disposable-server qualification passed.

## 0.6.11 - Endstone 0.11.17 / Bedrock 26.70

- Port exact storage/container hooks to BDS 1.26.70.3 and update Endstone APIs.
- Qualify the Linux native provider and bundle wheel with live writes, full restart persistence and clean shutdown.

## 0.6.10 - Endstone 0.11.16 update

- Target BDS 1.26.65.1 / runtime 26.65 and the exact Endstone 0.11.16 SDK/runtime.
- Refresh native binary identities, private hook addresses and instruction fingerprints from verified upstream inputs.
- Persist custom container names through both native name fields and the save-policy flag; capture the saved name rather than a container translation label.
- Add complete-wheel live writes, nested bundle contents and full restart persistence qualification.
- Pass the Linux exact native build, complete-wheel live writes, full restart persistence and clean shutdown; preserve previous exact profiles as historical evidence.

# Changelog

## 0.6.9 - 2026-10-28

Update the exact native target to Minecraft 26.60 / BDS 1.26.60.6 and Endstone 0.11.15 (CPython 3.14). Refresh private addresses, instruction guards, and changed object layouts. Qualification evidence records the executed runtime checks.

## 0.6.8 - 2026-10-12

Update the pinned SDK and exact native runtime for Endstone 0.11.14. Refresh native addresses and binary guards, rebuild matching packages, and qualify them on disposable BDS 1.26.52.3 servers. Preserve historical 0.11.13 profiles and evidence.

## 0.6.7 - Endstone 0.11.13 / Minecraft 1.26.52

- Update the pinned SDK and runtime gates to Endstone 0.11.13 and BDS 1.26.52.3 / runtime 26.52.
- Refresh native hook addresses, binary identities, and instruction fingerprints.
- Keep network protocol 2193 and preserve earlier compatibility evidence.

## 0.6.6 - 2026-09-27

Bundle and register the matching native provider from the inspector wheel; verify native checksums and matching versions. Test dependency loading with a real BDS startup and the AntiGrief 1.5.18 adapter. Keep the bridge's exception types local so malformed NBT raises the correct Python exception inside Endstone. Read native versions through the actual bound metadata method. The isolated bridge test now uses the same LLVM unwinder loaded by the actual Endstone host.

## 0.6.5 â€” Endstone 0.11.12

- Update the SDK and native Endstone guards to 0.11.12; retain BDS 1.26.51.1, runtime 26.51, and CPython 3.14.
- Refresh Endstone binary identities and private addresses where used; preserve exact runtime checks and historical 0.11.11 evidence.
- Keep the portable package requirement at Endstone >=0.11.11 without an upper bound.

## 0.6.4-alpha.1

- Release the 1.26.51 / Endstone 0.11.11 compatibility preparation as source and a portable API wheel.
- Native runtime qualification remains pending; see `RELEASE_NOTES.md`.

## 0.6.4 â€” BDS 1.26.51 / Endstone 0.11.11

- Select game 1.26.51, actual server package 1.26.51.1, and Endstone 0.11.11.
- Raise command-wheel requirements to Endstone >=0.11.11 with no upper bound.
- Verify both official 1.26.51.1 downloads against Endstone's server metadata.
- Record the v0.11.11 SDK commit and generated symbol-table fingerprints.
- Default target preparation to this known release and retain 1.26.50.5 as history.
- Keep native deployment qualification pending the adapter port and live tests.


## Unreleased ? BDS 1.26.50.5 preparation

- Record supplied Linux and Windows archive/executable fingerprints.
- Accept Endstone >=0.11.10 in command wheels without an upper version bound.
- Add target preparation and a gate that rejects unqualified native releases.
- Keep old exact ABI profiles active until the new Endstone runtime is available
  and new server layouts have been verified.


## 0.6.3

- Made diagnostic SNBT output safe for UTF-8 logs and SQLite TEXT by rendering invalid native bytes as literal `\xNN` escapes. Canonical NBT values and keys still preserve the original bytes for exact restore.
- Added native-wheel SQLite persistence tests for the reported invalid byte at position 6125, malformed UTF-8, all byte values, valid Unicode, and embedded NULs.
- Clarified that consumers must serialize canonical snapshots with `ensure_ascii=True`; safe SNBT alone does not make unescaped canonical JSON safe for SQLite TEXT.

## 0.6.2

- Fixed live block/container and player-inventory capture failures on non-UTF-8 NBT strings. The Python bridge now preserves their bytes with reversible UTF-8 `surrogateescape` handling for values, compound keys, NBT patch paths, and SNBT output.

## 0.6.1

- Updated the exact native adapter, release matrix, and packaged headers to BDS 1.26.45 with Endstone v0.11.10.
- Downloaded and checksum-verified the official BDS 1.26.45.1 Linux and Windows archives.
- Remapped and fingerprint-verified the private storage-item, tracker, and container-lifetime entry points against both new executables.
- Renamed the exact adapter surface and build switches from the 26.44 family to 26.45 so stale identifiers cannot be packaged.

## 0.6.0

- Updated the exact native adapter, release matrix, and packaged headers to BDS 1.26.44 with Endstone v0.11.9.
- Remapped and fingerprint-verified the private Linux and Windows storage-item, tracker, and container-lifetime entry points against the official BDS 1.26.44.3 executables.
- Recorded the official server archive URLs and SHA-256 checksums used for the ABI update.
- Hardened the ABI research scanner against Capstone skip-data pseudo-instructions encountered in the 1.26.44 Windows binary.

## 0.5.2

- Rebuilt the unchanged BDS 1.26.40 adapter against Endstone v0.11.8.
- Preserved the verified BDS 1.26.40.8 native entry points, fingerprints, and archive checksums.

## 0.5.1

- Fixed the Linux exact adapter startup fallback by replacing the stale 1.26.33 `CreateTracker` RIP displacement in its instruction fingerprint with the verified BDS 1.26.40.8 bytes.
- Added named native-bridge verification results to startup warnings so runtime-version mismatches and individual private-symbol fingerprint failures are distinguishable.

## 0.5.0

- Updated the exact native adapter and release matrix to BDS 1.26.40 with Endstone v0.11.7.
- Remapped and fingerprint-verified the private Linux and Windows storage-item, tracker, and container-lifetime entry points against the official BDS 1.26.40.8 executables.
- Recorded the official server archive URLs and SHA-256 checksums used for the ABI update.
- Renamed the 26.30 adapter surface and build switches to the 26.40 family so stale adapter identifiers cannot be shipped accidentally.

## 0.4.9

- Exposed live vanilla bundle contents non-destructively by flattening cloned native stacks, including nested item NBT and player-inventory reads.
- Added transactional block-container bundle writes with exact 1.26.33 dynamic-container tracking, pre-write lifetime escrow, whole-container verification, and complete rollback.
- Added live Shelf and Chiseled Bookshelf read/edit views, strict 3/6-slot validation, inspector menu diagnostics, and a revision-safe shelf shop example.
- Hardened the CPython 3.14 bridge with exact scalar-type identity, a version handshake, dependency-error preservation, nested-NBT wheel smoke tests, and complete vendored-module checks.
- Expanded the private-symbol release gate and validated pinned container-owner storage before transferring native bundle lifetimes.

## 0.4.8

- Fixed the Linux BlockData plugin load failure caused by importing private `EndstonePlayer` RTTI from Endstone's runtime.
- Added build-time and release-time rejection of unresolved concrete `EndstonePlayer` symbols, including a regression fixture for the reported typeinfo symbol.
- Preserved exact BDS 1.26.33 player inventory capture and writes through the public player validity and inventory notification APIs.

## 0.4.7

- Added exact live player inventory capture and writes for main inventory, armor, offhand, and Ender Chest slots.
- Added canonical bundle/storage-item NBT editing inside player inventory slots.
- Added full preflight item validation, whole-inventory revision conflicts, Python bridge methods, C++ service access, and portable tests.
- Added header-only C++ and Python views for vanilla bundles and custom `minecraft:storage_item` contents.
- Stabilized protected-branch check names and required release tags to identify a commit already merged into protected `main`.

## 0.4.6

- Added `/bd menu` and made bare `/bd` open a single guarded player form that navigates every registered locate, inspect, inventory, audit, and state command.
- Added strict form-result validation, stale-callback and duplicate-form suppression, permission rechecks, lifecycle cleanup, back navigation, and confirmations for inventory and block-state writes.
- Kept typed commands and console help fully available while adding route, malformed-input, close, send-failure, quit, death, and command-registration regression coverage to the CPython 3.14 test wheel.

## 0.4.5

- Promoted the beta.32 native API, package-local CPython 3.14 command wheels, and complete BDS 1.26.33 release bundles to the stable release line.
- Preserved the Endstone 0.11.6 compatibility target and `endstone:blockdata:v2` service ABI while publishing stable artifact names and release metadata.

## 0.4.5-beta.32

- Fixed every `/bd` coordinate overload to match Endstone 0.11's real argument contract, removed silent player-feet fallback, and added safe selected-container and explicit `at <x> <y> <z>` mutation targets.
- Made `/bd locate` filter actual containers, sort nearest-first, and report chest, barrel, and colored shulker capacity, occupied slots, item previews, and actor-capture misses.
- Added occupied-only native inventory snapshots, explicit container capacity and capture status, bounded exact actor/container access, and consistent reference-model container metadata.
- Versioned the cross-DSO service as `endstone:blockdata:v2` so mixed old/new native plugins and wheels fail lookup safely instead of sharing incompatible C++ layouts.
- Added registration tests for all 13 command usages plus regressions for negative coordinates, empty containers, sparse audit changes, invalid targets, conflicts, and bridge recovery.
- Included capture completeness and container metadata in snapshot revisions, and bounded `/bd inspect` canonical-NBT chat output with an explicit truncation count while keeping occupied inventory separately summarized.
- Preserved Linux host-resolved Endstone plugin imports while retaining selective build- and release-time rejection of unresolved private Bedrock ABI symbols.

## 0.4.5-beta.31

- Fixed Endstone 0.11 logger calls so the inspector passes one rendered string instead of unsupported logging-style positional arguments.
- Replaced the universal command wheel with exact-built CPython 3.14 Linux and Windows wheels that bundle `_endstone_blockdata_live` package-locally.
- Added strict package-local bridge loading that ignores stale top-level extensions and preserves dependency or ABI import failures.
- Added same-platform relocated-wheel smoke tests plus cross-platform wheel-tag, binary-format, entry-point, command, permission, and packaging validation.
- Included the matching wheel inside every complete BDS 1.26.33 ZIP and its per-platform checksum contract.

## 0.4.5-beta.30

- Normalized Endstone's `26.33` runtime build string against the packaged `1.26.33` target so the exact native adapter can enable on the supported server.
- Moved the command-test wheel and bundled live bridge validation to CPython 3.14, including required `cp314`/`cpython-314` ABI checks.
- Added safe Endstone v0.11.6 build-metadata/development-suffix validation and runtime-versus-expected mismatch diagnostics before public-adapter fallback.
- Pinned the wheel runtime, release interpreter, and proven Conan 2.31.1 toolchain so tagged rebuilds cannot silently drift from the supported Endstone 0.11.6 contract.

## 0.4.5-beta.29

- Replaced unsafe Linux Bedrock ABI stubs with the matching Endstone tag's real implementations, fixing the `ItemStackBase` destructor load failure and the other strong unresolved NBT/item symbols.
- Added a strong functional native item bridge that scopes the live Level registry and atomically resolves `CanPlaceOn`/`CanDestroy` without weak symbol shims.
- Focused exact native releases on BDS 1.26.33 with Endstone v0.11.6 for Linux and Windows.
- Added build- and package-time symbol gates plus relocatable-RPATH checks for both the native plugin and bundled Python bridge.
- Added deep-copy-safe NBT values, deterministic revisions, validated conflict policies, and stricter live patch/region input handling.
- Updated the Endstone 0.11 test wheel, registered `/bd` command metadata, exercised every handler, and made the live bridge requirement explicit.
- Synchronized release metadata and made CI publish complete ZIP/checksum assets and beta prereleases.

## 0.4.5-alpha.9

- Replaced one-off private-header downloads with Endstone's Conan dependency graph.
- Added the public Endstone Cloudsmith Conan remote for the patched `raknet/4.081-mojang` recipe.
- Added Boost, EnTT, GLM, magic_enum, Microsoft GSL, base64, fmt, expected-lite and RakNet package wiring.
- Added Conan profile/toolchain generation for Clang 18/libc++ on Linux and clang-cl/lld-link on Windows.
- Kept exact BDS 1.26.32 and 1.26.33 builds isolated and diagnostic.

## 0.4.5-alpha.9

- Fixed the Endstone plugin macro inheritance error by removing `final` from plugin classes.
- Switched exact Windows builds to clang-cl, lld-link and Ninja inside the Visual Studio 2022 developer environment.
- Added the exact RakNet header source required by Endstone private Bedrock headers.
- Synchronized workflow, package, CMake and source-release versions.
- Included the actual hidden `.github/workflows/ci.yml` files in the release package.


## 0.4.5-alpha.9

### Fixed

- Fixed Linux exact-build exit code 126 by invoking `scripts/build_exact.sh` through `bash`; the build no longer depends on Git preserving an executable bit.
- Moved Linux exact builds to Ubuntu 24.04 with explicit Clang 18, libc++ 18 and libc++abi 18.
- Replaced the unsupported Windows `clang-cl`/Ninja exact build with Visual Studio 2022 and MSVC x64.
- Added native-command exit checks to the PowerShell build script.
- Added failed-build diagnostic artifacts containing CMake logs and cache data.
- Hardened exact-build version/platform validation and release checksum generation.

## 0.4.5-alpha.9

- Added deterministic CMake install layouts for exact native builds.
- Added stable BDS- and platform-specific plugin filenames.
- Added raw `.dll`/`.so`, complete ZIP package, package manifest, and SHA-256 generation.
- Added GitHub Actions artifact uploads for every exact Windows and Linux build.
- Added automatic GitHub Release publishing when tag `v0.4.5-alpha.9` is pushed.
- Added release-tag validation and repeatable release asset replacement.
- Removed the unpinned Windows Ninja action and install Ninja through Python instead.
- Added package-integrity verification before artifacts are uploaded.

## 0.4.5-alpha.9

- Added complete canonical live block-actor NBT capture for supported containers.
- Added every container slot and nested item user-data tag, including enchantments, lore, custom data, `CanPlaceOn`, and `CanDestroy`.
- Added supported actor/container NBT writes, resulting-tag validation, dirty marking, and client updates.
- Registered the live API as Endstone service `endstone:blockdata`.
- Added `_endstone_blockdata_live` Python bridge source for live captures from Python plugins.
- Added C++ and Python anti-grief container capture examples.
- Added inventory-level audit diffs and fixed initial in-memory snapshot location handling.
- Made whole-container `Items` replacement transactional: the adapter validates every slot and item before mutating the live container.

## 0.2.0-alpha.2

- Added exact Minecraft Bedrock 26.30-family runtime gate.
- Pinned BDS 1.26.32 to Endstone v0.11.5 and BDS 1.26.33 to Endstone v0.11.6.
- Added native block-actor lookup through the exact Endstone dimension implementation.
- Added block-actor metadata, typed container inventory, container save-SNBT capture, dirty marking, and client update calls.
- Added exact-build shell and PowerShell build scripts.
- Added Windows/Linux GitHub Actions source-build matrix for both supported BDS builds.
- Kept arbitrary raw BlockActor NBT round-trip disabled because the required general save/load ABI is not publicly declared by these Endstone versions.

## 0.1.0-alpha.1

- Initial portable BlockData architecture and public Endstone block state adapter.
