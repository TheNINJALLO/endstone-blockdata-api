# Build status

Version: **0.6.12**

Qualified target: **Endstone 0.11.18**, **BDS 1.26.71.1 / 26.71**, protocol **2259**,
CPython **3.14**, Linux x86-64.

SDK commit: `d90d27a2add4991c5fd24c6440bf80f3bedc92e5`.

The Linux native provider and matching CPython 3.14 wheel passed compilation, relocated import, bundle-only startup, live block/container/item/bundle writes, full restart persistence and clean shutdown. Portable C++ and Python checks passed on Linux and Windows.

[Successful qualification](https://github.com/TheNINJALLO/endstone-blockdata-api/actions/runs/49943335156). Executed checks and the tested source
commit `0bfd25ea5f300e5dd3d04f204df3d6710b4c4641` are recorded in `evidence/endstone-0.11.18/probe.json`. Release: [v0.6.12](https://github.com/TheNINJALLO/endstone-blockdata-api/releases/tag/v0.6.12).
No connected client was used. Windows native support remains unqualified.

Historical records, including `native-qualification-endstone-0.11.12.json`, remain
under `evidence/`.
