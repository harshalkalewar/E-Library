from rest_framework import serializers
from .models import Feedback

class FeedbackSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.id')

    class Meta:
        model = Feedback
        fields = '__all__'

    def create(self, validated_data):
        feedback = Feedback.objects.create(
            user=validated_data['user'],
            ebook=validated_data['ebook'],
            review=validated_data['review']
        )
        return feedback

    def update(self, instance, validated_data):
        instance.review = validated_data.get('review', instance.review)
        instance.save()
        return instance




