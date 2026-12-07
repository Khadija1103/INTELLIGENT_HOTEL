from rest_framework import serializers
from .models import Tarea


class TareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarea
        fields = ["id", "descripcion", "estado", "fecha_creacion"]
        read_only_fields = ["id", "fecha_creacion"]

    def validate_descripcion(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "La descripción no puede estar vacía."
            )

        if len(value) > 255:
            raise serializers.ValidationError(
                "La descripción no puede superar los 255 caracteres."
            )

        return value
