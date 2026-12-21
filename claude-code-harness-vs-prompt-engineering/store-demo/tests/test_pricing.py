from store.pricing import line_total


def test_line_total():
    assert line_total(1999, 2) == 3998
