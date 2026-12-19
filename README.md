# Clarke Courtroom for GenLayer

Built by gracetyn.

Clarke returns as a working AI courtroom. The first Clarke was a
prototype landing page and stewards rightly rejected it, inviting a
resubmission once a functional Intelligent Contract or working project
existed. This is that resubmission: a real contract that hears two
sided disputes and rules on chain.

## Live demo

https://commandku.github.io/clarke-courtroom-genlayer/

The demo reads every stored ruling live from the contract and renders
the verdict, judge reasoning, and evidence quote from each side. It
also prepares hear_case payloads for new cases. No private key needed.

## Contract

GenLayer Studio chain 61999 contract `0x82050FB7d804E74095eF3caC3c317a070f52Ec71`.

Explorer https://genlayer-explorer.vercel.app/address/0x82050FB7d804E74095eF3caC3c317a070f52Ec71

## Why this needs GenLayer

Adjudication is the core GenLayer use case. A normal smart contract
cannot read two evidence pages and judge between them. This contract
does, inside the contract logic:

1. A case brings a claim, a defense, and one public HTTPS evidence
   page for each side.
2. Validators independently fetch BOTH evidence pages with
   nondeterministic web access (gl.nondet.web.get).
3. An LLM judge inside the contract (gl.nondet.exec_prompt) weighs
   claim against defense and must quote exact evidence from each side.
4. Validators repeat the judgement independently and consensus must
   agree: CLAIM_UPHELD, CLAIM_REJECTED, or SPLIT.
5. Verdict, judge reasoning, and both quotes are stored on chain.

Storage is the receipt. The product is nondeterministic evidence
reading plus LLM adjudication settled by validator consensus, with
prompt injection guardrails treating both pages as untrusted data.

## Seeded live cases

Sample cases are seeded on chain from examples/fixtures/, covering a
freelancer payment dispute and a course refund dispute. See the live
demo for stored rulings and reasoning, examples/example_cases.md for
exact inputs.

## Architecture

See docs/ARCHITECTURE.md. Tests: python3 tests/test_courtroom.py

## Quote validation

Steward review on 19 December 2026 found a padded quote flaw in the
previous version: quotes were checked after stripping whitespace, so a
quote with surrounding space, tab, or newline could be accepted even
though that padded form is not a literal substring of its source page.
That is fixed and redeployed. The leader now rejects any quote whose
original form differs from its stripped form. claim_quote and defense_quote must be
nonempty, at most 240 characters, unpadded, and literal substrings of
the corresponding fetched claim and defense evidence pages, with no truncation. Every
validator independently refetches the pages and applies the same
unpadded literal check before verdict or payout agreement. Only the
exact validated quote is stored and displayed. Padded quotes are
rejected outright, never normalized. Local proof:
`python3 tests/test_quote_validation.py`.

## Safety

Testnet only, zero cost. No funds held, no admin role, the web app
never asks for a private key.
