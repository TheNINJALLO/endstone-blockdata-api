Endstone BlockData API v0.6.12 targets Endstone 0.11.18 / BDS 1.26.71.1 / runtime 26.71, protocol 2259 and CPython 3.14 on Linux x86-64.

The Linux native provider and matching CPython 3.14 wheel passed compilation, relocated import, bundle-only startup, live block/container/item/bundle writes, full restart persistence and clean shutdown. Portable C++ and Python checks passed on Linux and Windows.

Install the matching inspector bundle wheel in `plugins/`; it includes the API and native provider. Replace files while stopped and preserve configuration/data. Native Windows support remains unqualified; no connected client was used. [Tested artifacts](https://github.com/TheNINJALLO/endstone-blockdata-api/actions/runs/49943335156). 
