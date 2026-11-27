from rest_framework.pagination import (
    CursorPagination,
    LimitOffsetPagination,
    PageNumberPagination,
)
from rest_framework.response import Response as DRFResponse


class CustomPageNumberPagination(PageNumberPagination):
    """Pages by number: ?page=2&page_size=20"""

    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100

    def get_paginated_response(self, data: list) -> DRFResponse:
        """Adds the number of pages and the current page to the answer."""
        return DRFResponse(
            data={
                "count": self.page.paginator.count,
                "pages": self.page.paginator.num_pages,
                "page": self.page.number,
                "next": self.get_next_link(),
                "previous": self.get_previous_link(),
                "results": data,
            }
        )


class CustomLimitOffsetPagination(LimitOffsetPagination):
    """Pages by limit and offset: ?limit=20&offset=40"""

    default_limit = 10
    max_limit = 100


class CustomCursorPagination(CursorPagination):
    """Pages by cursor: ?cursor=cD0xNg%3D%3D"""

    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100
    ordering = "-id"
