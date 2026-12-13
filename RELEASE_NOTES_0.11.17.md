Targets **Endstone 0.11.17**, **Minecraft Bedrock 26.70 / BDS 1.26.70.3**, protocol **2259**, and **CPython 3.14** on Linux x86-64.

Ports storage-item flattening to the new stack context wrapper, refreshes dynamic-container hooks and binary guards, and adapts the Endstone hashed-string and permission-loader APIs.

The native provider and matching bundle wheel passed build, relocated import, headless bundle-only startup, dependent Antigrief checks, invalid NBT/stale snapshot rejection, live block/container/user-NBT/bundle writes, full restart persistence and clean shutdown. Portable C++ and 89 Python tests passed on Linux and Windows.

Install the matching inspector wheel in `plugins/` while the server is stopped, preserve configuration/data, and use `endstone==0.11.17`. Release assets include exact checksums and qualification evidence. Native Windows support remains unqualified. No connected client was used; arbitrary raw non-container BlockActor save/load is not claimed.
