# Build status

Version: **0.6.13**

Target: Endstone **0.11.19**, BDS **1.26.71.1 / 26.71**, protocol **2259**, CPython **3.14**.

SDK: `25983c3ab0504aff5f6eaa0b08b3b50693db3c28`.

The Linux bundle passed startup, block, container, item and bundle writes, restart persistence and clean shutdown. Portable C++ and Python tests passed on Linux and Windows.

[Candidate qualification](https://github.com/TheNINJALLO/endstone-blockdata-api/actions/runs/53167462778) tested `59c88573a95bfb7faad8dbefd35aac4e7070bf7d`.
The [report](evidence/endstone-0.11.19/probe.json) records the results. The [stable release](https://github.com/TheNINJALLO/endstone-blockdata-api/releases/tag/v0.6.13)
includes a separate qualification report for the final tagged commit.

No connected client was used. Native Windows support remains unqualified.
Historical records include `native-qualification-endstone-0.11.12.json`.
