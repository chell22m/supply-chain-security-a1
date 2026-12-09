import pytest

from supply_chain_security_a1 import main


def test_function_get_latest_checkpoint():
    result = main.get_latest_checkpoint()
    assert result is not None


def test_function_get_log_entry():
    result = main.get_log_entry(3081622600)
    assert result is not None


def test_function_get_log_entry_invalid_value_1():
    result = main.get_log_entry("hello world")
    assert result is None


def test_function_get_log_entry_invalid_value_2():
    result = main.get_log_entry(-1)
    assert result is None


def test_function_inclusion():
    result = main.inclusion(3081622600, "artifact.md")
    assert result is True


def test_function_inclusion_debug():
    result = main.inclusion(3081622600, "artifact.md", debug=True)
    assert result is True


def test_function_inclusion_missing_artifact():
    result = main.inclusion(3081622600, "../artifact.md")
    assert result is False


def test_function_consistency():
    params = {
        "treeID": "1193050959916656506",
        "treeSize": 5114308,
        "rootHash": "aa9f28964e1205576a05cbc6b66222124142b9fb15d803f55d8cbb1d74e766d7",
    }
    result = main.consistency(params)
    assert result is True


def test_function_consistency_debug():
    params = {
    "treeID": "1193050959916656506",
       "treeSize": 5114308,
        "rootHash": "aa9f28964e1205576a05cbc6b66222124142b9fb15d803f55d8cbb1d74e766d7",
    }
    result = main.consistency(params, debug=True)
    assert result is True


def test_function_consistency_missing_values():
    params = {"treeID": "1193050959916656506", "treeSize": 5114308}
    result = main.consistency(params)
    assert result is False
