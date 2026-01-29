from rest_framework import generics, status, permissions
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserSerializer, RegisterSerializer, ChangePasswordSerializer



class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            'message':'User Created Successfully',
            'user':UserSerializer(user).data,
            'tokens':{
                'refresh':str(refresh),
                'access':str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED
        )


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'message':'Logged in!',
                'user' : UserSerializer(user.data),
                'tokens':
                {
                    'refresh':str(refresh),
                    'access':str(refresh.access_token),
                }
                },status=status.HTTP_200_OK
            )
        else:
            return Response(
                {'message':'invalid credentials'},
                status= status.HTTP_401_UNAUTHORIZED
            )