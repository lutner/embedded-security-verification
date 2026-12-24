import pytest

from device.random_source import RandomSource


@pytest.mark.parametrize("length", [1, 12, 16, 24, 32, 1024])
def test_random_output_length(length):
    source = RandomSource()

    result = source.generate(length)

    assert isinstance(result, bytes)
    assert len(result) == length

@pytest.mark.parametrize("length", [0, -1, -32])
def test_invalid_length(length):
    source = RandomSource()

    with pytest.raises(ValueError):
        source.generate(length)
#  test_invalid_length_type
@pytest.mark.parametrize("length", ["32", 16.0, None, [], {}, True])
def test_invalid_length_type(length):
    source = RandomSource()

    with pytest.raises(TypeError):
        source.generate(length)        
# test_random_outputs_differ 
def test_random_outputs_differ():
    source = RandomSource()

    output1 = source.generate(32)
    output2 = source.generate(32)

    assert output1 != output2