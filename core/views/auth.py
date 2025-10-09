from django.contrib.auth.hashers import check_password
from rest_framework.decorators import api_view

from core.models import User
from core.serializers.auth_serializers import LoginSerializer
from core.utils.response import APIResponse


@api_view(['POST'])
def login(request):

    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return APIResponse.validation_error(serializer.errors)

    username = serializer.validated_data.get('username')
    password = serializer.validated_data.get('password')

    try:
        # Get user by email
        user = User.objects.select_related('role', 'tenant').get(email=username)
    except User.DoesNotExist:
        return APIResponse.error('Invalid Credentials!')

    if not check_password(password, user.password):
        return APIResponse.error('Invalid Credentials!')

        # Prepare user response safely
    response_data = {
        'id': user.id,
        'email': user.email,
        'scope': user.scope,
        # Use whichever name field your model actually has
        'name': user.name,
        'role': {
            'id': user.role.id,
            'name': user.role.name,
            'has_full_access': user.role.has_full_access,
            'permissions': [] if user.role.has_full_access else user.role.permissions,

        } if user.role else {},
        'tenant': {
            'id': user.tenant.id,
            'name': user.tenant.name
        } if user.tenant else None,
    }


    return APIResponse.success(response_data)

