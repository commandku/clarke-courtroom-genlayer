# Architecture

Built by gracetyn.

hear_case(title, claim, defense, claim_url, defense_url)
  -> validators fetch both evidence pages (gl.nondet.web.get)
  -> LLM judge weighs both sides (gl.nondet.exec_prompt)
  -> verdict + reasoning + one exact quote per side
  -> consensus on verdict only (gl.vm.run_nondet)
  -> ruling stored, demo renders via get_all_rulings

Guardrails: length caps, HTTPS only, evidence URLs must differ, page
truncation, verdict allowlist, empty reasoning or quotes rejected,
untrusted data rule against prompt injection.

## Quote validation guardrail

The leader rejects padded quotes outright: a quote whose original form differs from its stripped form, with surrounding space, tab, or newline, fails. Valid quotes are nonempty, unpadded,
at most 240 characters, never truncated, and present as a literal
substring of the exact page text it fetched. Validators do not trust
the leader quotes. Each validator independently fetches the
claim and defense evidence pages and checks claim_quote and defense_quote against its own fetched text before
applying the existing verdict agreement check. A quote absent from
the corresponding fetched page makes the validator return false, so
unsupported quotes cannot reach storage as exact evidence.
