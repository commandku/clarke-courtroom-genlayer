# Changelog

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
