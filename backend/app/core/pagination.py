from typing import Sequence, TypeVar

from app.schemas.common import PaginationParams, PaginatedResponse


T = TypeVar("T")


def create_paginated_response(
    items: Sequence[T],
    total: int,
    pagination: PaginationParams,
) -> PaginatedResponse[T]:

    pages = (
        (total + pagination.page_size - 1) // pagination.page_size
        if total > 0
        else 0
    )

    return PaginatedResponse(
        items=list(items),
        total=total,
        page=pagination.page,
        page_size=pagination.page_size,
        pages=pages,
    )