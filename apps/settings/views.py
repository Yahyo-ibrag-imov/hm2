from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services.redis_service import AuthorRedisService

class AuthorListView(APIView):
    def get(self, request):
        authors = AuthorRedisService.get_all_authors()
        return Response(authors)

    def post(self, request):
        name = request.data.get("name")
        if not name:
            return Response({"error": "Name required"}, status=status.HTTP_400_BAD_REQUEST)

        # Генерируем ID как длину текущего списка + 1
        new_id = len(AuthorRedisService.get_all_authors()) + 1
        AuthorRedisService.add_author(new_id, name)
        return Response({"id": new_id, "name": name}, status=status.HTTP_201_CREATED)


class AuthorDetailView(APIView):
    def get(self, request, pk):
        author = AuthorRedisService.get_author(pk)
        if not author:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(author)

    def delete(self, request, pk):
        AuthorRedisService.delete_author(pk)
        return Response(status=status.HTTP_204_NO_CONTENT)
