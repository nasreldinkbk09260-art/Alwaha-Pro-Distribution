# Alwaha-Pro public distribution

This repository hosts public, verified Alwaha-Pro release artifacts only.

- Android APK downloads and their SHA-256 sidecars
- APK signing certificate fingerprint information
- Release notes and build provenance

The application source code remains in the separate `Alwaha-Pro` source repository.
Do not upload source archives, signing keystores, passwords, API secrets, or private build credentials here.

## Download Android beta releases

- [Browse all public Android releases](https://github.com/nasreldinkbk09260-art/Alwaha-Pro-Distribution/releases)

Choose the newest release marked **Pre-release**, then download the APK, its SHA-256 sidecar, and the signing certificate from that same release. The `releases/latest/download` URL is reserved for GitHub's latest non-prerelease release, so it is not used for beta downloads.

## Verify an APK

Download `Alwaha-Pro-Android.apk` and `Alwaha-Pro-Android.apk.sha256` from the same release, then run:

```sh
sha256sum -c Alwaha-Pro-Android.apk.sha256
```

Compare the attached signing certificate information with the certificate of an already-installed app before attempting an in-place update.
