from django.core.paginator import Paginator

class CustomPagination:

    def __init__(self, queryset, page_number=1, page_size=10):

        self.page_number = int(page_number)
        self.page_size = int(page_size)

        self.paginator = Paginator(queryset, self.page_size)

        self.page_obj = self.paginator.get_page(self.page_number)

    def get_paginated_data(self):
        return list(self.page_obj)

    def get_pagination_response(self):
        return {
            "total": self.paginator.count,
            "total_pages": self.paginator.num_pages,
            "current_page": self.page_obj.number,
            "page_size": self.page_size,
            "has_next": self.page_obj.has_next(),
            "has_previous": self.page_obj.has_previous(),
        }