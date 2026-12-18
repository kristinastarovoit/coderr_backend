"""Pagination settings for offer API responses."""

from rest_framework.pagination import PageNumberPagination


class OffersSetPagination(PageNumberPagination):
    """Paginate offers with a configurable page size."""

    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100