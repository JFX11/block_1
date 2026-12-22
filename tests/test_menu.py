from src.block_1.project_expenses import menu
import pytest
from contextlib import nullcontext as does_not_raise


class TestMenu:
    @pytest.mark.parametrize(
        "price, res, expectation",
        [
            ("144000", 14400000, does_not_raise()),
            ("135", 13500, does_not_raise()),
            ("13.1", 1310, does_not_raise()),
            ("13.15", 1315, does_not_raise()),
            ("sdfvsv", "ValueError", pytest.raises(ValueError)),
        ],
    )
    def test_to_kopeck(self, price, res, expectation):
        with expectation:
            assert menu.to_kopecks(price) == res

    @pytest.mark.parametrize(
        "kopecks, res",
        [
            (14400000, "144000.00"),
            (13500, "135.00"),
            (1310, "13.10"),
            (1315, "13.15"),
        ],
    )
    def test_format_kopecks(self, kopecks, res):
        assert menu.format_kopecks(kopecks) == res
