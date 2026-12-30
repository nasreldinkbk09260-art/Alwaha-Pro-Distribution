# Alwaha-Pro public distribution

This repository hosts public, verified Alwaha-Pro release artifacts only.

- Android APK downloads and their SHA-256 sidecars
- APK signing certificate fingerprint information
- Release notes and build provenance

The application source code remains in the separate private `Alwaha-Pro` source repository.
Do not upload source archives, signing keystores, passwords, API secrets, or private build credentials here.

## Download Android beta releases

- [Download the current official Android beta APK](https://alwaha-pro.pages.dev/download)

The short `https://alwaha-pro.pages.dev/download` route opens the official live-download section at `https://alwaha-pro.pages.dev/official/#download`. That page resolves the newest verified public beta from GitHub Releases, so the shortcut does not need to be changed for each build.
- [Browse verified public Android beta releases and verification files](https://github.com/nasreldinkbk09260-art/Alwaha-Pro-Distribution/releases)
- [Official Alwaha-Pro website](https://alwaha-pro.pages.dev/)
- [Official Facebook page](https://www.facebook.com/share/1HweNWAsqA/)
- [Recommend Alwaha-Pro](https://alwaha-pro.pages.dev/official/#recommend)
- [Official support email](mailto:AlwahaPro.app@gmail.com)

Choose the newest release marked **Pre-release**, then download the APK, its SHA-256 sidecar, and the signing certificate from that same release. The `releases/latest/download` URL is reserved for GitHub's latest non-prerelease release, so it is not used for beta downloads.

New beta releases are built from the private source repository's `main` branch only after the configured SQL and security checks pass and CI verifies that the APK signing certificate matches the established Alwaha-Pro update certificate.

The current validated source head is `60b68f2eec8a1300bc7bebb8ed5c1ad3857972c9`. This revision also audits the separate Admin app's locked `minimatch` and `tar` security overrides before its web UI is built. The next public beta is produced from this source head only after mobile visual acceptance, Android signing, certificate and checksum verification all pass.

The public beta pipeline validates the Reels options overlay above video by temporarily moving the real production action button into the video fixture, then restoring its original DOM position and attributes. CI checks inline JavaScript, microphone cleanup, voice-note preview before sending, recovered-audio MIME handling, offline media recovery, retained home-feed cache behavior, and Reels overlay layering before packaging; it then verifies the APK signature, established update certificate and checksum.

## Verify an APK

Download `Alwaha-Pro-Android.apk` and `Alwaha-Pro-Android.apk.sha256` from the same release, then run:

```sh
sha256sum -c Alwaha-Pro-Android.apk.sha256
```

Compare the attached signing certificate information with the certificate of an already-installed app before attempting an in-place update.

Each beta release includes build metadata that identifies the source commit and CI workflow run, so the published APK can be traced to its verified build.

## Ownership and permitted use

Alwaha-Pro's original application code, brand, original interface designs, project documentation, and other project-owned materials are proprietary and all rights are reserved by their respective rights holders. Public access to this APK is permission to download, install, and use the application as a user under the official Terms of Use; it is not a license to copy, modify, redistribute, resell, or create derivative products from the proprietary Alwaha-Pro materials without prior written permission, except where applicable law permits.

Third-party libraries, fonts, icons, and bundled components remain subject to their own upstream licenses and notices. This notice does not override or remove any third-party license.

See the [official Terms of Use](https://alwaha-pro.pages.dev/official/terms.html) for the current user-facing terms. The official website is hosted separately on Cloudflare Pages; the source repository and this public distribution repository have different visibility and purposes.
