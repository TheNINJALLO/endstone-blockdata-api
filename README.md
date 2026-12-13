# Endstone BlockData API v0.6.11

Supports **Endstone 0.11.17**, **Minecraft Bedrock 26.70 / BDS 1.26.70.3**,
protocol **2259**, and **CPython 3.14** on Linux x86-64.

The exact native provider and matching bundle wheel passed compilation,
relocated import, bundle-only startup, live block/container/item/bundle writes,
persisted restart and clean shutdown. Portable tests also passed on Windows.

Download [v0.6.11](https://github.com/TheNINJALLO/endstone-blockdata-api/releases/tag/v0.6.11).
Install the matching inspector bundle wheel in `plugins/`; it includes the API
and native bridge. Use Python 3.14 and `endstone==0.11.17`. Stop the server,
replace older package files, preserve configuration/data, then restart.

Native Windows support remains unqualified. Headless qualification used no
connected client. Arbitrary raw non-container BlockActor save/load is not claimed.

See [installation](docs/INSTALL.md), [build status](BUILD_STATUS.md), and the
[qualification record](compatibility/bds-1.26.70.json).
Previous documentation is [preserved here](docs/history/endstone-0.11.16.md).
