# Changelog

## 0.1.2

Padded quote steward fix, 19 December 2026. The previous version
checked quotes after stripping whitespace, so a padded quote could
pass even though its padded form was absent from the source page.
Leader and validators now reject any quote with surrounding space,
tab, or newline outright, before agreement checks. Quotes must be
nonempty, unpadded, at most 240 characters, and literal substrings
of the fetched pages. Added tests proving padded quotes are rejected
by leader and validator, exact quotes pass, and absent quotes fail.
Redeployed to Studio 61999 at 0x82050FB7d804E74095eF3caC3c317a070f52Ec71 and reseeded.

## 0.1.1

Quote validation steward fix. Leader quotes must now be nonempty
literal substrings of the corresponding fetched pages, at most 240
characters and never truncated. Validators independently fetch both
pages and reject leader quotes absent from their fetched text, in
addition to verdict agreement. Added tests proving invented quotes
are rejected and exact quotes accepted.

## 0.1.0

Functional Clarke resubmission. Two sided AI courtroom contract with
evidence quotes and judge reasoning stored on chain, live demo, seeded
sample cases.
