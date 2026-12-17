# Install v0.6.12

The qualified `v0.6.12` build targets Endstone 0.11.18 / BDS 1.26.71.1 / runtime
26.71 and CPython 3.14 on Linux x86-64. Download the matched
builds from [the release](https://github.com/TheNINJALLO/endstone-blockdata-api/releases/tag/v0.6.12).

Stop the server, replace the matching plugin files, and preserve configuration/data.
Install the matching inspector bundle wheel in `plugins/`; it includes the API and native provider. Use `endstone==0.11.18` with Python 3.14. The combined API deployment
requires glibc 2.38 or newer. Native Windows support remains unqualified.

The exact binary guards reject mismatched BDS or Endstone runtimes. Headless
qualification used no connected client; its scope is recorded in `evidence/endstone-0.11.18/probe.json`.
