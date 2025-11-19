from rest_framework import serializers
from apps.ebooks.models import Ebook, Bookmark

class EbookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ebook
        fields = '__all__'

    def create(self, data):
        ebook = Ebook.objects.create(
            name=data['name'],
            author=data['author'],
            category=data['category'],
            url=data['url'],
            tag=data['tag']
        )
        return ebook


class BookmarkSerializer(serializers.ModelSerializer):

    class Meta:
        model = Bookmark
        fields = '__all__'

    def create(self, data):
        bookmark = Bookmark.objects.create(
            user=data['user'],
            ebook=data['ebook']
        )

        return bookmark