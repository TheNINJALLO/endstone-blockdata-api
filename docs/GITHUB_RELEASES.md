# Publishing BlockData v0.6.11

Build the exact 1.26.70 candidate and run all CI and disposable-server gates.
Publish only the exact successful commit and its checksum-verified wheel and native assets.
After qualification:

```sh
git tag v0.6.11
```
The approved publisher verifies the tested wheel hash before uploading release assets.
