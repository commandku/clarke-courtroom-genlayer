# Submission draft, not yet submitted

Built by gracetyn.

Title: Clarke Courtroom, a working AI courtroom on GenLayer

Category: Projects (working app plus intelligent contract), or
Intelligent Contracts if that slot fits better.

Description: Clarke was first submitted as a prototype and stewards
invited resubmission after building a functional Intelligent Contract
or working project. Clarke Courtroom is that resubmission. It hears two
sided disputes: validators fetch claim and defense evidence pages, an
LLM judge inside the contract weighs both sides and must quote exact
evidence from each, and consensus settles CLAIM_UPHELD, CLAIM_REJECTED,
or SPLIT with judge reasoning stored on chain. The live demo renders
every ruling with reasoning and quotes and prepares new case payloads.
Seeded cases cover a freelancer payment dispute and a refund dispute.

Evidence:
- Repo: https://github.com/commandku/clarke-courtroom-genlayer
- Demo: https://commandku.github.io/clarke-courtroom-genlayer/
- Contract: 0x6cdcfad8Be002C1e6292f0e75734974A502c79f7 on GenLayer Studio chain 61999
- Explorer: https://genlayer-explorer.vercel.app/address/0x6cdcfad8Be002C1e6292f0e75734974A502c79f7

Points rationale: direct response to steward feedback, working product
instead of prototype, core GenLayer adjudication with visible AI
reasoning and seeded live rulings. Comparable accepted work scored 120
and 200 points.

Quote validation update: steward review correctly identified that a
nonempty invented quote could previously be stored. The contract now
requires claim_quote and defense_quote to be nonempty literal substrings of the
corresponding fetched claim and defense evidence pages, at most 240 characters with no
truncation. Validators independently fetch both pages and reject any
leader quote absent from their fetched text, in addition to verdict
agreement. Tests in tests/test_quote_validation.py prove invented
quotes are rejected in leader and validator checks and exact quotes
are accepted. Built by gracetyn.

Quote validation redeploy: contract 0x6cdcfad8Be002C1e6292f0e75734974A502c79f7,
deploy tx 0x7854f5504cd975d5a7530c1e0cdfa7e58afbbbff262492a703ea423cfe87a917.
Two seeded rulings verified by live read, designer payment dispute
CLAIM_UPHELD and course refund dispute SPLIT, with quotes present as
literal substrings of their evidence pages.
