import jsonschema
from rest_framework import serializers
from .models import Cliente, Proceso
from jsonschema.exceptions import ValidationError as JsonSchemaValidationError

ISO_24774_SCHEMA = {
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Proceso ISO/IEC/IEEE 24774",
  "description": "Estructura estándar de un archivo .pro generado por el editor",
  "type": "object",
  "required": ["nombre", "proposito", "resultados_esperados"],
  "properties": {
    "nombre": {
      "type": "string",
      "description": "Nombre descriptivo del proceso"
    },
    "proposito": {
      "type": "string",
      "description": "El objetivo principal del proceso"
    },
    "autor": {
      "type": "string"
    },
    "resultados_esperados": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string"
      },
      "description": "Lista de resultados tangibles al ejecutar el proceso"
    },
    "actividades": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["nombre_actividad", "tareas"],
        "properties": {
          "nombre_actividad": {
            "type": "string"
          },
          "tareas": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string"
            }
          }
        }
      }
    }
  }
}

class ProcesoMetadataSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proceso
        fields = ['id', 'nombre_proceso', 'fecha_actualizacion', 'cliente']

class ProcesoCompletoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proceso
        fields = '__all__'
        read_only_fields = ['fecha_creacion', 'fecha_actualizacion', 'usuario']

    def validate_estructura_iso24774(self, value):
        try:
            jsonschema.validate(instance=value, schema=ISO_24774_SCHEMA)
        except JsonSchemaValidationError as e:
            raise serializers.ValidationError(f"El JSON no cumple con la estructura ISO 24774 requerida. Detalle: {e.message}")
        return value
