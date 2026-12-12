# Code Signing and Distribution

*KE4CON Engineering Standard v1.2.2 — how every app is built, signed and shipped.*

> **In a nutshell.** Every app ships **signed** builds: Windows through Azure Trusted Signing, macOS through
> an Apple Developer ID certificate plus notarization. Both are paid for and set up (confirmed 2026-12-11).
> Signing runs in GitHub Actions from account-level secrets, so pushing a version tag produces signed
> installers for both. The same pipeline still builds unsigned output when signing is unavailable, and the
> docs always explain how to get past the unsigned-app warnings.

The specific account names, endpoints, profiles and the local signer's folder are **not** in this public
repository; they live in the private part of the user-level CLAUDE.md on Jim's computers
(`templates/user-CLAUDE.md`).

---

## Status (confirmed by the owner, 2026-12-11)

- **Windows:** Azure Trusted Signing — set up.
- **macOS:** Apple Developer ID Application certificate + notarization — set up.
- Both are wired into GitHub Actions through **account-level** Secrets and Variables (github.com →
  Settings → Secrets and variables → Actions), so every repository inherits them.

**Do not conclude a project ships unsigned** just because its `release.yml` sign step is guarded by
`if: <secret present>`, or a comment says "until it is set the job builds an UNSIGNED build". The guards
are the normal pattern, and account-level secrets are not visible from inside a repository — their absence
from the repo is not evidence they are unset. Treat "signed on both platforms" as the baseline for every
app unless the owner says otherwise.

## Rules for every app

- **Signed builds are the primary download** — signed Windows binaries avoid the SmartScreen "unknown
  publisher" warning; signed **and notarized** macOS apps avoid the Gatekeeper "unidentified developer" block.
- **Signing is an optional, credential-gated step**, off when its credentials are absent, so the same
  pipeline produces signed or unsigned output.
- **Always document the unsigned fallback** in the Installation Guide: the exact clicks past SmartScreen
  and Gatekeeper, in case signing lapses.
- **Never handle signing certificates, keys or passwords directly** — they are credentials. Scripts call the
  standard signing tools with values supplied through environment variables or GitHub Secrets.
- **Keep all signing configuration out of the workflow files.** The YAML holds only `secrets.*` / `vars.*`
  references (encrypted and masked in logs), so even a public repository exposes nothing.
- Before wiring new sign commands, confirm the specifics with the owner (which Windows signing service;
  which macOS notarization credential).

## Windows (Azure Trusted Signing)

- **In CI:** account Variables `AZURE_SIGNING_ENDPOINT`, `AZURE_SIGNING_ACCOUNT`,
  `AZURE_SIGNING_CERT_PROFILE`; account Secrets `AZURE_TENANT_ID`, `AZURE_CLIENT_ID`,
  `AZURE_CLIENT_SECRET`. The sign step uses `azure/trusted-signing-action`, gated on
  `if: ${{ vars.AZURE_SIGNING_ACCOUNT != '' }}`. The certificate profile is publisher-level, so one profile
  signs every app.
- **Locally:** one central signer on the Windows build machine (a generic `sign.ps1` + `metadata.json`,
  using the Azure `sign` tool with `az login` authentication). Each repository has only a tiny
  `build/sign-windows.ps1` shim that finds the central signer through `$env:SIGN_SCRIPT` →
  `$env:SIGNING_DIR\sign.ps1` → the default location, and calls it. No per-repository signing config,
  secrets or metadata. Not logged in → signing skips cleanly and the build is unsigned.

## macOS (Developer ID + notarization)

- Runs on GitHub's macOS runner — **no physical Mac is needed at signing time**; push a tag from Windows.
- Account Secrets: `APPLE_SIGNING_IDENTITY` (the on-switch, e.g. "Developer ID Application: <name> (<team>)"),
  `APPLE_CERT_P12_BASE64` / `APPLE_CERT_PASSWORD` (the exported certificate and key),
  `APPLE_API_KEY_P8_BASE64` / `APPLE_API_KEY_ID` / `APPLE_API_ISSUER_ID` (an App Store Connect API key).
  The job is gated on `if: env.APPLE_SIGNING_IDENTITY != ''`.
- Every .NET/Avalonia app needs `build/entitlements.mac.plist` with the three hardened-runtime exceptions
  (`allow-jit`, `allow-unsigned-executable-memory`, `disable-library-validation`) or notarization fails, and
  a `build/make-macos-app.sh` that builds the `.app` (and `.dmg`).
- **Signing order:** inner libraries (dylibs) → main executable → the bundle (never `--deep`); then notarize
  the `.app`, staple, repackage the `.dmg`, sign the `.dmg`.
- The one-time certificate export (`.p12`) is easiest on a Mac; the API key is a portal download. After
  that, all signing is in the cloud.

## Sharing it across repositories

Model workflow: APRS-Command's `.github/workflows/release.yml` (mirrored by ActivationPlanner). Every
repository uses the same account-level Secrets/Variables and the identical signing steps; build steps differ
per app. Optionally host a reusable workflow in `KE4CON/.github` that each app calls.
