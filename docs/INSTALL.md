# Install v0.6.12

Download `v0.6.12` from [GitHub Releases](https://github.com/TheNINJALLO/endstone-blockdata-api/releases/tag/v0.6.12).
The exact native assets target Linux x86-64, Endstone 0.11.18, BDS 1.26.71.1 / 26.71,
and CPython 3.14. Check the included SHA-256 files before installing.

Stop the server and replace older BlockData package files while preserving
configuration/data. Install `endstone_blockdata_inspector-0.6.12-cp314-cp314-linux_x86_64.whl`
in `plugins/`. This wheel supplies the Python API, command plugin and native
bridge. Restart and check the `/bd` command and startup log.

Use `endstone==0.11.18`. The exact native bridge fails closed on mismatched
server/runtime binaries. Windows native support remains unqualified.
