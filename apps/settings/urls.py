from django.urls import path
from apps.settings.views import AuthorListView, AuthorDetailView

urlpatterns = [
    path("authors/", AuthorListView.as_view(), name="author-list"),
    path("authors/<int:pk>/", AuthorDetailView.as_view(), name="author-detail"),
]
