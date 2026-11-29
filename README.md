# Alwaha-Pro public distribution

This repository hosts public, verified Alwaha-Pro release artifacts only.

- Android APK downloads and their SHA-256 sidecars
- APK signing certificate fingerprint information
- Release notes and build provenance

The application source code remains in the separate `Alwaha-Pro` source repository.
Do not upload source archives, signing keystores, passwords, API secrets, or private build credentials here.

## Verify an APK

Download `Alwaha-Pro-Android.apk` and `Alwaha-Pro-Android.apk.sha256` from the same release, then run:

```sh
sha256sum -c Alwaha-Pro-Android.apk.sha256
```

The signing certificate file is informational and should be compared with the certificate of an already-installed app before attempting an in-place update.
