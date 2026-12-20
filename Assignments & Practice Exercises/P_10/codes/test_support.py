from unittest.mock import Mock
import pytest
from pydantic import ValidationError
from support import Ticket,classify

def test_golden_response():
    client=Mock()
    expected=Ticket(category='network',priority='high',summary='Company-wide VPN outage')
    client.responses.parse.return_value.output_parsed=expected
    assert classify(client,'test-model','All employees lost VPN') == expected
    assert client.responses.parse.call_args.kwargs['text_format'] is Ticket

def test_invalid_priority():
    with pytest.raises(ValidationError):
        Ticket(category='network',priority='urgent',summary='VPN outage')

def test_refusal():
    client=Mock();client.responses.parse.return_value.output_parsed=None
    with pytest.raises(ValueError): classify(client,'test-model','ticket')

def test_extra_field():
    with pytest.raises(ValidationError):
        Ticket(category='network',priority='high',summary='VPN',extra='bad')
