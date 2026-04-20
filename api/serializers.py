from rest_framework import serializers

from django.contrib.auth.models import User

class UserRegistrationSerialiser(serializers.ModelSerializer):
    """Serializer for user registration"""

    name = serializers.CharField()
    password = serializers.CharField(style={'input_type': 'password'})
    password_confirm = serializers.CharField(style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['name', 'email', 'password', 'password_confirm']
        write_only_fields = ['password', 'password_confirm']

    def validate_name(self, value):

        qs = User.objects.filter(username__iexact=value)
        if qs.exists():
            raise serializers.ValidationError(f'Username {value} already exist')
        
        return value
    
    def validate_email(self, value):

        qs = User.objects.filter(email__exact=value)
        if qs.exists():
            raise serializers.ValidationError(f'Email {value} already exist')
        
        return value

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({'password_confirm': 'Passwords do not match'})
        return attrs
    
    def create(self, validated_data):

        validated_data.pop('password_confirm')

        user = User(
            email=validated_data['email'],
            username=validated_data['name']
        )

        user.set_password(validated_data['password'])
        user.save()
        return user
    

class UserSerializer(serializers.ModelSerializer):
    """Serializer for user data (read-only)"""

    name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'date_joined']
        read_only_fields = fields

    def get_name(self, obj):
        return obj.username