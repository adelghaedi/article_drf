from django.urls import path

from . import views

urlpatterns = [
    path("", views.ArticleListView.as_view()),
    path("<int:pk>", views.ArticleDetailView.as_view()),
    path("add", views.AddArticleView.as_view()),
    path("update/<int:pk>", views.UpdateArticleView.as_view()),
    path("delete/<int:pk>", views.DeleteArticleView.as_view()),
]
