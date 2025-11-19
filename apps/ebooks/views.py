from django.http import HttpResponseRedirect
from rest_framework import generics, status
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.ebooks.models import Ebook, Bookmark
from apps.ebooks.serializers import EbookSerializer, BookmarkSerializer
from django.core.mail import send_mail
from eLibrary.settings import EMAIL_HOST_USER
from django.contrib.auth.models import User
from rest_framework.decorators import api_view



class EbookView(generics.ListCreateAPIView):
    queryset = Ebook.objects.all()
    serializer_class = EbookSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter]
    search_fields = ['^name', '=category', '=tag']


    def perform_create(self, serializer):
        serializer.save()
        users = User.objects.all()
        for user in users:
            if user.email:
                send_mail("Release of new book",
                          f"This is to notify you that a new book has finally released. You can read it.",
                          EMAIL_HOST_USER,
                          [user.email]
                          )

# Adding and removing bookmarks
class BookmarkView(generics.CreateAPIView, generics.DestroyAPIView):
    queryset = Bookmark.objects.all()
    serializer_class = BookmarkSerializer
    permission_classes = [IsAuthenticated]



# Returns link for social sharing of e-book and online reading
@api_view(['GET'])
def share_book(request, pk):
    book = Ebook.objects.filter(id=pk).first()
    if book:
        return Response(book.url)

    return Response({"message": "Book not found"}, status=status.HTTP_400_BAD_REQUEST)





