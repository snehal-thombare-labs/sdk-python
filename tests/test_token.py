import pytest
from pydantic import SecretStr

from proofline import AsyncProoflineClient, ProoflineClient

MESSAGE = "The Proofline token contains a character that cannot be used."


@pytest.mark.parametrize("client_class", [ProoflineClient, AsyncProoflineClient])
@pytest.mark.parametrize("token", ["abc\u00e9", "abc\x00", "abc\x7f", "abc\u200b"])
@pytest.mark.parametrize("source", ["plain", "wrapped"])
def test_unsendable_token_is_refused_before_any_request(client_class, token, source):
    given = SecretStr(token) if source == "wrapped" else token
    with pytest.raises(ValueError) as caught:
        client_class(given)
    assert str(caught.value) == MESSAGE


@pytest.mark.parametrize("client_class", [ProoflineClient, AsyncProoflineClient])
@pytest.mark.parametrize("token", ["abc\u00e9", "abc\x7f", "abc\u200b"])
def test_unsendable_environment_token_is_refused(client_class, token, monkeypatch):
    monkeypatch.setenv("PROOFLINE_TOKEN", token)
    with pytest.raises(ValueError) as caught:
        client_class()
    assert str(caught.value) == MESSAGE
