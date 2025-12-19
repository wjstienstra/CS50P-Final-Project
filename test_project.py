from project import get_bitcoin_price, get_halving_time, get_all_time_high, get_bitcoin_sentiment, final_score
import pytest

#Test to see wheter data from the web returns the appropriate value types
def test_get_bitcoin_price():
    assert type(get_bitcoin_price()) == int

def test_get_halving_time():
    assert type(get_halving_time()) == int

def test_get_all_time_high():
    assert type(get_all_time_high()) == tuple

def test_get_bitcoin_sentiment():
    assert type(get_bitcoin_sentiment()) == int

def test_final_score():
    result = final_score(50,50,50)
    assert 0 <= result <= 100

