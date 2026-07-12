from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser

from .models import Article
from .serializers import ArticleSerializer


class ArticleListView(APIView):
    def get(self, request):
        queryset = Article.objects.all()
        serializer = ArticleSerializer(queryset, many=True)
        return Response(serializer.data)


class ArticleDetailView(APIView):
    def get(self, request, pk):
        try:
            instance = Article.objects.get(pk=pk)
            serializer = ArticleSerializer(instance)
            return Response(serializer.data)
        except Article.DoesNotExist:
            return Response(
                {
                    "error": "Article does not exist with id",
                }
                , status=status.HTTP_404_NOT_FOUND
            )


class AddArticleView(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def post(self, request):
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid():
            instance = serializer.save()

            # Change is_active field and save instance
            instance.is_active = False
            instance.save()

            return Response(ArticleSerializer(instance).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdateArticleView(APIView):
    def put(self, request, pk):
        try:
            instance = Article.objects.get(id=pk)
            serializer = ArticleSerializer(instance=instance, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({"Response": "Updated"}, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Article.DoesNotExist:
            return Response({"error": "Article does not exist with id"}, status=status.HTTP_404_NOT_FOUND)


class DeleteArticleView(APIView):
    def delete(self, request, pk):
        try:
            instance = Article.objects.get(id=pk)
            instance.delete()
            return Response({"Response": "Deleted"}, status=status.HTTP_204_NO_CONTENT)

        except Article.DoesNotExist:
            return Response({"error": "Article does not exist with id"}, status=status.HTTP_404_NOT_FOUND)
