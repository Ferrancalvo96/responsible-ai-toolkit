import pytest
from model import audit

def test_gap():
    r=audit([("A",1,1),("B",1,0)])
    assert r["demographic_parity_gap"]==1
    assert r["equal_opportunity_gap"]==1

def test_undefined():
    assert audit([("A",0,0),("B",1,1)])["equal_opportunity_gap"] is None

def test_invalid():
    with pytest.raises(ValueError):
        audit([("A",2,1)])
