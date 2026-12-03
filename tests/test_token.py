import pytest

from proofline import AsyncProoflineClient, ProoflineClient


@pytest.mark.parametrize("client_class", [ProoflineClient, AsyncProoflineClient])
@pytest.mark.parametrize("token", ["abc\u00e9", "abc\x00", "abc\x7f", "abc\u200b"])
def test_unsendable_token_is_refused_before_any_request(client_class, token):
    with pytest.raises(ValueError, match="token contains a character") as caught:
        client_class(token)
    assert token not in str(caught.value)
