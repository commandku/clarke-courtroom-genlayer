const $ = (id) => document.getElementById(id);
$("prepare").addEventListener("click", () => {
  const payload = { function: "hear_case", args: [$("title").value.trim(), $("claim").value.trim(), $("defense").value.trim(), $("claimUrl").value.trim(), $("defenseUrl").value.trim()] };
  $("payload").textContent = JSON.stringify(payload, null, 2) + "\n\nPaste these args into hear_case in GenLayer Studio. Validators will fetch both evidence pages and rule.";
});
