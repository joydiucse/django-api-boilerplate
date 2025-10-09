from rest_framework import serializers

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(
        max_length=150,
        required=True,
        error_messages={
            'required': 'Username is required',
            'blank': 'Username cannot be empty'
        }
    )
    password = serializers.CharField(
        min_length=6,
        required=True,
        error_messages={
            'required': 'Password is required',
            'blank': 'Password cannot be empty',
            'min_length': 'Password must be at least 6 characters long'
        }
    )
