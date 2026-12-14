import { createClient } from "https://esm.sh/genlayer-js@2.2.1";
import { studioDevnet } from "https://esm.sh/genlayer-js@2.2.1/chains";
const studionet = { ...studioDevnet, id: 61999, rpcUrls: { default: { http: ["https://studio.genlayer.com/api"] } } };
const CONTRACT = "0x30c3560E5CA84A57aD4a9BE5455128387B0F5531";
const client = createClient({ chain: studionet });
const status = document.getElementById("liveStatus");
const box = document.getElementById("rulings");
function esc(s) { return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
try {
  const raw = await client.readContract({ address: CONTRACT, functionName: "get_all_rulings", args: [] });
  const rulings = JSON.parse(String(raw));
  status.textContent = "Live read succeeded. " + rulings.length + " ruling(s) stored on chain at " + CONTRACT;
  box.innerHTML = rulings.slice().reverse().map((r) => `
    <article class="audit">
      <strong>Case #${esc(r.id)} ${esc(r.case_title)}</strong>
      <div><span class="verdict v-${esc(r.verdict)}">${esc(r.verdict)}</span></div>
      <p><em>Claim:</em> ${esc(r.claim)}</p>
      <p><em>Defense:</em> ${esc(r.defense)}</p>
      <p><em>Judge reasoning:</em> ${esc(r.reasoning)}</p>
      <div class="quote">Claim evidence: "${esc(r.claim_quote)}"<br><a href="${esc(r.claim_evidence_url)}">${esc(r.claim_evidence_url)}</a></div>
      <div class="quote">Defense evidence: "${esc(r.defense_quote)}"<br><a href="${esc(r.defense_evidence_url)}">${esc(r.defense_evidence_url)}</a></div>
    </article>`).join("") || "<p>No rulings yet.</p>";
} catch (error) {
  status.textContent = "Live read is warming up. Contract evidence is linked in the README.";
  box.innerHTML = "<pre>" + esc(error && error.message ? error.message : error) + "</pre>";
}
