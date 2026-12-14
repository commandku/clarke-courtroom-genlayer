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
