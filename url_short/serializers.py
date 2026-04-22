import string
import random

from rest_framework import serializers

from url_short.models import Link

class ShortenUrlSerializer(serializers.ModelSerializer):
    
    original_url = serializers.URLField(required=True)
    custom_code = serializers.CharField(max_length=10, required=False, write_only=True)

    class Meta:
        model = Link
        fields = ['original_url', 'custom_code']

    def validate_custom_code(self, value):

        if Link.objects.filter(code=value).exists():
            raise serializers.ValidationError('This custom code is already in use.')
        
        if len(value.split()) > 1:
            raise serializers.ValidationError('Custom code cannot contain spaces.')

        return value
    
    def generate_unique_code(self):

        while True:
            code = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
            if not Link.objects.filter(code=code).exists():
                return code

    def create(self, validated_data):

        if 'custom_code' not in validated_data:    
            validated_data['custom_code'] = self.generate_unique_code()

        return Link.objects.create(
            user=self.context['request'].user,
            original_url=validated_data['original_url'],
            code=validated_data['custom_code']  
        )
        
class LinkSerializer(serializers.ModelSerializer):

    user_id = serializers.SerializerMethodField()

    class Meta:
        model = Link
        fields = ['id', 'user_id', 'original_url', 'code', 'clicks', 'created_at']
        read_only_fields = fields

    def get_user_id(self, obj):
        return obj.user.id
    