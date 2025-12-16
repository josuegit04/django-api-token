from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from miApp.models import Persona
from .serializers import PersonaSerializer
import random

@api_view(['GET'])
def get_persona_random(request):
    pks = Persona.objects.values_list('pk', flat=True)
    if not pks:
        return Response({"error": "No hay personas"}, status=404)
    random_pk = random.choice(pks)
    persona = Persona.objects.get(pk=random_pk)
    serializer = PersonaSerializer(persona)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_personas(request):
    personas = Persona.objects.all()
    serializer = PersonaSerializer(personas, many=True)
    return Response(serializer.data)