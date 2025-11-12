from django.urls import path
from .views import home, author_view, author_actions

urlpatterns = [
    path('', home, name='home'),
    path('author/', author_view, name='author'),
    path('author/<int:pk>/', author_actions, name='author_detail'),
]
