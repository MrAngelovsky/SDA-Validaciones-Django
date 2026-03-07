from django.core.cache import cache
from django.contrib.auth.hashers import check_password, make_password
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserSerializer
from .models import User


# ---------------- REGISTRO ----------------
class RegisterView(APIView):

    def post(self, request):
        serializer = UserSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Usuario registrado correctamente"},
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------------- LOGIN ----------------
class LoginView(APIView):

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")
        
        # BRUTE FORCE PROTECTION
        client_ip = request.META.get('REMOTE_ADDR', 'unknown')
        cache_key = f'login_attempts_{email}_{client_ip}'
        attempts = cache.get(cache_key, 0)
        
        if attempts >= 5:
            return Response(
                {"error": "Demasiados intentos fallidos. Intente más tarde."},
                status=status.HTTP_429_TOO_MANY_REQUESTS
            )

        # GENERIC ERROR MESSAGE TO PREVENT ENUMERATION
        generic_error_response = Response(
            {"error": "Credenciales incorrectas"},
            status=status.HTTP_400_BAD_REQUEST
        )

        try:
            user = User.objects.get(email=email)

            if check_password(password, user.password):
                # SUCCESSFUL LOGIN
                cache.delete(cache_key) # Reset attempts
                return Response(
                    {
                        "message": "Login exitoso",
                        "name": user.name
                    },
                    status=status.HTTP_200_OK
                )
            elif user.password == password:
                # FALLBACK FOR PLAINTEXT PASSWORDS (AUTO-UPDATE HASH)
                user.password = make_password(password)
                user.save()
                cache.delete(cache_key)
                return Response(
                    {
                        "message": "Login exitoso",
                        "name": user.name
                    },
                    status=status.HTTP_200_OK
                )
            else:
                # INVALID PASSWORD
                cache.set(cache_key, attempts + 1, timeout=300) # Lock for 5 minutes
                return generic_error_response

        except User.DoesNotExist:
            # USER NOT FOUND
            cache.set(cache_key, attempts + 1, timeout=300)
            return generic_error_response