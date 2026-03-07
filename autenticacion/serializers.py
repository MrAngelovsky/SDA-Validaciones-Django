from rest_framework import serializers
from .models import User
import re
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):

    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['name', 'email', 'password', 'confirm_password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    # -------- VALIDACIÓN NAME --------
    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("El nombre es obligatorio.")

        if value.isnumeric():
            raise serializers.ValidationError("El nombre no puede contener solo números.")

        return value

    # -------- VALIDACIÓN EMAIL --------
    def validate_email(self, value):
        if not value:
            raise serializers.ValidationError("El correo es obligatorio.")

        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(email_regex, value):
            raise serializers.ValidationError("Formato de correo inválido.")

        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("El correo ya está registrado.")

        return value

    # -------- VALIDACIÓN PASSWORD --------
    def validate_password(self, value):
        if not value:
            raise serializers.ValidationError("La contraseña es obligatoria.")

        if len(value) < 8:
            raise serializers.ValidationError("La contraseña debe tener mínimo 8 caracteres.")

        return value

    # -------- VALIDACIÓN GLOBAL --------
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({
                "confirm_password": "Las contraseñas no coinciden."
            })

        return data

    # -------- CREAR USUARIO --------
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        validated_data['password'] = make_password(validated_data['password'])
        return User.objects.create(**validated_data)