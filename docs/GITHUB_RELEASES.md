# GitHub release process

Version `v0.6.11` targets Endstone 0.11.17 / BDS 1.26.70.3. Merge only after
portable tests, exact Linux build, relocated wheel import, live writes, restart
persistence and clean shutdown succeed for the exact source commit.

The approved main-branch publisher selects that tested source, downloads its
artifacts, rechecks qualification and hashes, creates the tag, uploads the exact
assets and publishes the release. Existing tags are immutable.

```sh
git tag v0.6.11
```
