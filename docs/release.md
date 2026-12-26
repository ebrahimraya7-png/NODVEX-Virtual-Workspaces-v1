# First Release

The `v0.1.0` tag is the first public release candidate. It contains the server,
Qt desktop client, QEMU manager, deployment configuration, tests, and
architecture documentation.

## Create release artifacts

```bash
./scripts/package-release.sh
sha256sum dist/nodvex-0.1.0-linux.tar.gz
```

The package requires Linux, Python 3.11+, Qt 6 runtime libraries, and QEMU/KVM
for virtual workspace execution.

## Publish to GitHub

1. Create a repository named `NODVEX`.
2. Add it as the `origin` remote.
3. Push `main` and the `v0.1.0` tag.
4. Push the `v0.1.0` tag to trigger `.github/workflows/release.yml`.
5. Confirm the workflow creates the GitHub Release and uploads the package
   and SHA-256 checksum.
6. Publish release notes from `CHANGELOG.md`.

