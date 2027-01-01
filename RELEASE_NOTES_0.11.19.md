BlockData 0.6.13 targets **Endstone 0.11.19** with Bedrock Dedicated Server **1.26.71.1** (26.71, protocol 2259) and CPython 3.14 on Linux x86-64.

The inspector bundle now uses the 0.11.19 SDK. Its native adapter rejects 0.11.18 even when the Bedrock server version matches.

## Upgrading

Stop the server and keep your configuration and data. Replace the previous plugin files and use `endstone==0.11.19`. Install the inspector bundle wheel in `plugins/`. It includes the API and native provider.

## Verification

The Linux bundle passed startup, block, container, item and bundle writes, restart persistence and clean shutdown. The server also rejected invalid NBT and stale snapshots. Portable C++ and Python tests passed on Linux and Windows. The tests ran without a connected player.
