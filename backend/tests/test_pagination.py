import pytest

from app.core.pagination import create_paginated_response
from app.schemas.common import PaginationParams


@pytest.mark.parametrize(
    "total, page_size, expected_pages",
    [
        (0, 20, 0),
        (1, 20, 1),
        (20, 20, 1),
        (21, 20, 2),
        (40, 20, 2),
        (45, 20, 3),
    ],
)
def test_page_count(total, page_size, expected_pages):
    pagination = PaginationParams(page=1, page_size=page_size)

    result = create_paginated_response(
        [],
        total,
        pagination,
    )

    assert result.pages == expected_pages


def test_invalid_page_number():
    with pytest.raises(ValueError):
        PaginationParams(page=0)


def test_page_size_cannot_exceed_100():
    with pytest.raises(ValueError):
        PaginationParams(page_size=101)
def test_first_page_offset():
    pagination = PaginationParams(page=1, page_size=20)
    assert pagination.offset == 0


def test_second_page_offset():
    pagination = PaginationParams(page=2, page_size=20)
    assert pagination.offset == 20


def test_third_page_offset():
    pagination = PaginationParams(page=3, page_size=20)
    assert pagination.offset == 40