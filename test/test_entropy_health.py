import pytest

from device.entropy_health import repetition_count_test
from device.entropy_health import adaptive_proportion_test

def test_rct_pass():

    data = bytes([0, 1, 0, 1, 1, 0])

    assert repetition_count_test(data) is True


def test_rct_fail():

    data = bytes([0, 0, 0, 0, 0])

    assert repetition_count_test(data) is False
# test_rct_below_cutoff
def test_rct_below_cutoff():
    data = bytes([1, 1, 1, 1])

    assert repetition_count_test(data, cutoff=5) is True
# test_rct_above_cutoff
def test_rct_above_cutoff():
    data = bytes([1, 1, 1, 1, 1, 1])

    assert repetition_count_test(data, cutoff=5) is False
# test_rct_empty_data
def test_rct_empty_data():
    with pytest.raises(ValueError):
        repetition_count_test(b"")  

# APT test
def test_apt_pass():

    data = bytes([0, 1, 0, 1, 1, 0, 1, 0])

    assert adaptive_proportion_test(data) is True

def test_apt_fail():

    data = bytes([0, 0, 0, 0, 0, 0, 0, 0])

    assert adaptive_proportion_test(data) is False
# test_apt_invalid_window_size
def test_apt_invalid_window_size():
    data = bytes([0, 1, 0, 1])

    with pytest.raises(ValueError):
        adaptive_proportion_test(data, window_size=8)   
# test_apt_below_cutoff             
def test_apt_below_cutoff():
    data = bytes([0, 1, 0, 1, 1, 0, 1, 0])

    assert adaptive_proportion_test(data, cutoff=5) is True
# test_apt_above_cutoff             
def test_apt_above_cutoff():
    data = bytes([0, 0, 0, 0, 0, 0, 0, 0])

    assert adaptive_proportion_test(data, cutoff=5) is False    
    