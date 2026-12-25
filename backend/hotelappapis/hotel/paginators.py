from rest_framework.pagination import PageNumberPagination

class RoomPaginator(PageNumberPagination):
    page_size = 3
    page_query_param = 'page'


class ServicePaginator(PageNumberPagination):
    page_size = 3
    page_query_param = 'page'