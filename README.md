# Endstone BlockData API v0.6.12

Stable release: [v0.6.12](https://github.com/TheNINJALLO/endstone-blockdata-api/releases/tag/v0.6.12).
Targets **Endstone 0.11.18**, **BDS 1.26.71.1 / runtime 26.71**, protocol **2259**,
**CPython 3.14**, Linux x86-64.

The Linux native provider and matching CPython 3.14 wheel passed compilation, relocated import, bundle-only startup, live block/container/item/bundle writes, full restart persistence and clean shutdown. Portable C++ and Python checks passed on Linux and Windows.

Stop the server, replace the matching plugin files, and preserve configuration/data.
Install the matching inspector bundle wheel in `plugins/`; it includes the API and native provider. Use Python 3.14 with `endstone==0.11.18`, then restart.

Native Windows support remains unqualified. Headless qualification used no
connected client. Exact native hooks continue to reject other server/runtime pairs.

See [build status](BUILD_STATUS.md), [the qualification record](compatibility/bds-1.26.71.json),
and [previous release documentation](docs/history/endstone-0.11.17.md).
