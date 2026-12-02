<!--
  Hand-written release notes for a nadludyna project: .github/release-notes/vX.Y.Z.md, which the
  release workflow passes to `gh release create --notes-file`. Without the file, GitHub writes the
  notes from the merged pull requests (sections from .github/release.yml).
  In English, like everything on GitHub; a Polish or Russian name or quote can come in as an
  insert. Fill the CAPS, drop what doesn't apply. The release title is "NAME vX.Y.Z".
-->

ONE OR TWO SENTENCES: what this release is, in the person's words. The first release says what the
project is; later ones say what is different now.

## How to get it
1. Download the archive for your system (below, under "Assets").
2. Unpack it and run `NAME.exe` (Windows) or `NAME` (Linux).

| System | File |
|---|---|
| Windows 10/11 | `NAME-vX.Y.Z-windows-amd64.zip` |
| Linux | `NAME-vX.Y.Z-linux-amd64.tar.gz` |

**Windows:** the program is not signed, so SmartScreen may warn about an unknown publisher:
"More info" → "Run anyway".

## What's new
- WHAT A PERSON NOTICES, one line each, most noticeable first
- fixes as what works now ("the queue survives a restart"), not as what was broken

SHA-256 checksums are in `SHA256SUMS.txt`.
