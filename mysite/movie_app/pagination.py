from rest_framework.pagination import PageNumberPagination


class MovieListAPIViewPagination(PageNumberPagination):
    page_size = 2


class CategoryListAPIViewPagination(PageNumberPagination):
    page_size = 2


class GenreListAPIViewPagination(PageNumberPagination):
    page_size = 5