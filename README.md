# checksum-verify

A small Python CLI for verifying SHA-256 checksums in release manifests.

Run `python3 checksum_verify.py SHA256SUMS` from the directory containing the files. Each manifest line contains a hex digest followed by a filename, as produced by `sha256sum`. The command exits with 1 on a mismatch or unreadable file and 2 for invalid input.

Both the text marker (two spaces) and binary marker (space followed by
an asterisk) are supported. Filenames are resolved relative to the current
working directory. Escaped filenames from sha256sum are not supported.
