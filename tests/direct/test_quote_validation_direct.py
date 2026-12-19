"""Official GenLayer direct mode quote validation test.

Run with genlayer-test installed:
    pytest tests/direct/test_quote_validation_direct.py -v
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_exact_quote_accepted_and_invented_quote_rejected_by_validator(
    direct_vm, direct_deploy, direct_alice
):
    contract = direct_deploy(str(ROOT / "clarke_courtroom.py"))
    direct_vm.sender = direct_alice
    direct_vm.mock_web(r".*example\.com/a.*", {"status": 200, "body": 'Delivered March 3 before deadline.'})
    direct_vm.mock_web(r".*example\.com/b.*", {"status": 200, "body": 'Files sent March 5 before March 6.'})
    direct_vm.mock_llm(r".*", json.dumps({'verdict': 'CLAIM_UPHELD', 'reasoning': 'ok', 'claim_quote': 'Delivered March 3', 'defense_quote': 'before March 6'}))

    contract.hear_case(*['T', 'claim', 'defense', 'https://example.com/a', 'https://example.com/b'])
    assert contract.get_count() == 1

    invented = dict({'verdict': 'CLAIM_UPHELD', 'reasoning': 'ok', 'claim_quote': 'Delivered March 3', 'defense_quote': 'before March 6'})
    invented["claim_quote"] = "invented quote not on page"
    assert direct_vm.run_validator(leader_result=invented) is False
    padded = dict({'verdict': 'CLAIM_UPHELD', 'reasoning': 'ok', 'claim_quote': 'Delivered March 3', 'defense_quote': 'before March 6'})
    padded["claim_quote"] = " " + padded["claim_quote"] + "\n"
    assert direct_vm.run_validator(leader_result=padded) is False
    assert direct_vm.run_validator(leader_result=dict({'verdict': 'CLAIM_UPHELD', 'reasoning': 'ok', 'claim_quote': 'Delivered March 3', 'defense_quote': 'before March 6'})) is True
