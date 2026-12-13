# Build status

Version: **0.6.11**

Qualified target: Endstone **0.11.17**, BDS **1.26.70.3 / 26.70**,
protocol **2259**, CPython **3.14**, Linux x86-64.

SDK: `8504e04d2660d616a33fbe0730419e357f27d840`.

The native plugin and wheel passed build, relocated import, headless bundle-only
startup, dependent Antigrief adapter checks, invalid NBT and stale snapshot
rejection, block/canonical actor/container/user-NBT/bundle writes, a full persisted
restart and clean shutdown. Portable C++ and 89 Python tests passed on Linux and Windows.

[Successful qualification](https://github.com/TheNINJALLO/endstone-blockdata-api/actions/runs/49142611063); hashes and executed checks are recorded
in `evidence/endstone-0.11.17/probe.json`. No connected client was used. Windows native support remains unqualified.
