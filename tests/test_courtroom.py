"""Local logic tests with a stubbed genlayer runtime.

Run: python3 tests/test_courtroom.py
The stub fakes web fetch and the LLM so validation, verdict handling,
quote storage, and view functions are exercised without a network.
"""
import sys
import types

gl = types.ModuleType("genlayer")
gl_types = types.ModuleType("genlayer.types")


class UserError(Exception):
    pass


class Return:
    def __init__(self, calldata):
        self.calldata = calldata


class Contract:
    pass


def deco(fn):
    return fn


gl.contract = types.SimpleNamespace(Contract=Contract)
gl.public = types.SimpleNamespace(write=deco, view=deco)
gl.vm = types.SimpleNamespace(UserError=UserError, Return=Return)
gl.message = types.SimpleNamespace(sender_address="0x00000000000000000000000000000000000000aa")
gl_types.u256 = int
sys.modules["genlayer"] = gl
sys.modules["genlayer.types"] = gl_types

PAGES = {
    "https://example.com/claim": "Delivered March 3, deadline March 6, client said thanks.",
    "https://example.com/defense": "Source files sent March 5, still before March 6.",
}
LLM = {"verdict": "CLAIM_UPHELD", "reasoning": "Delivery beat the deadline on both pages.",
       "claim_quote": "Delivered March 3", "defense_quote": "before March 6"}


class Resp:
    def __init__(self, body):
        self.status = 200
        self.body = body.encode()


gl.nondet = types.SimpleNamespace(
    web=types.SimpleNamespace(get=lambda url: Resp(PAGES[url])),
    exec_prompt=lambda prompt, response_format=None: dict(LLM),
)
gl.vm.run_nondet = lambda leader, validator: leader() if validator(Return(leader())) else (_ for _ in ()).throw(AssertionError("validator disagreed"))

sys.path.insert(0, ".")
import clarke_courtroom as mod
import json

c = mod.ClarkeCourtroom.__new__(mod.ClarkeCourtroom)
c.__init__()
assert c.get_count() == 0 and c.get_latest() == "" and c.get_all_rulings() == "[]"
case_id = c.hear_case("Payment dispute", "Delivered on time", "Late and incomplete",
                      "https://example.com/claim", "https://example.com/defense")
assert case_id == 0 and c.get_count() == 1
entry = json.loads(c.get_latest())
assert entry["verdict"] == "CLAIM_UPHELD"
assert entry["claim_quote"] and entry["defense_quote"] and entry["reasoning"]
assert json.loads(c.get_ruling(0))["case_title"] == "Payment dispute"
assert c.get_ruling(99) == ""
for bad in [("", "c", "d", "https://a.example", "https://b.example"),
            ("T", "", "d", "https://a.example", "https://b.example"),
            ("T", "c", "d", "http://a.example", "https://b.example"),
            ("T", "c", "d", "https://same.example", "https://same.example")]:
    try:
        c.hear_case(*bad)
        raise AssertionError("expected UserError")
    except UserError:
        pass
LLM["verdict"] = "GUILTY"
try:
    c.hear_case("T", "c", "d", "https://example.com/claim", "https://example.com/defense")
    raise AssertionError("expected UserError for bad verdict")
except UserError:
    pass
assert c.get_count() == 1
print("ALL TESTS PASSED")
