from django.urls import path
from apps.ebooks.views import EbookView, BookmarkView, share_book

urlpatterns = [
    path('', EbookView.as_view(), name='ebook'),
    path('bookmarks/', BookmarkView.as_view(), name='bookmark'),
    path('bookmarks/<int:pk>', BookmarkView.as_view(), name='delete-bookmark'),
    path("share/<int:pk>/", share_book),
    ]
