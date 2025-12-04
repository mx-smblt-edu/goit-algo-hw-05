import pytest

from task2.binary_search import binary_search

VALUES = [1.5, 4.4, 6.1, 10.2, 13.7, 27.9, 29.2, 37.0, 43.6, 48.1, 50.5]


@pytest.mark.parametrize("value, expected", [
    (1.1, (3, 1.5)),
    (1.5, (3, 1.5)),
    (6.1, (2, 6.1)),
    (10.1, (3, 10.2)),
    (10.2, (3, 10.2)),
    (10.3, (4, 13.7)),
    (27.9, (1, 27.9)),
    (33.3, (4, 37.0)),
    (43.0, (4, 43.6)),
    (43.7, (3, 48.1)),
    (43.6, (2, 43.6)),
    (50.5, (4, 50.5)),
    (50.6, (4, None))
])
def test_binary_search(value, expected) -> None:
    result = binary_search(VALUES, value)

    assert result == expected
