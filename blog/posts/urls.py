# posts/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list_create, name='category-list-create'),
    path('categories/<int:pk>/', views.category_detail_update_delete, name='category-detail-update-delete'),
    path('categories/search/', views.category_search, name='category-search'),
    path('categories/<int:category_pk>/topics/', views.category_topics, name='category-topics'),

    path('topics/', views.topic_list_create, name='topic-list-create'),
    path('topics/<int:pk>/', views.topic_detail_update_delete, name='topic-detail-update-delete'),
    path('topics/search/', views.topic_search, name='topic-search'),

    path('posts/', views.post_list_create, name='post-list-create'),
    path('posts/<int:pk>/', views.post_detail_update, name='post-detail-update'),
    path('posts/<int:pk>/delete/', views.post_delete, name='post-delete'),
    path('categories/view/<int:pk>/', views.category_detail_standard, name='category-detail-standard'),

    path('users/posts/', views.user_posts, name='user-posts'),
]