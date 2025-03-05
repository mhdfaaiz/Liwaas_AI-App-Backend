from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import ChatMessage
from .serializers import ChatMessageSerializer


# Create your views here.
@api_view(['POST'])
def save_chat(request):
    serializer = ChatMessageSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Chat sasved successfully"}, status=201)
    return Response(serializer.errors, status=400)

@api_view(['GET'])
def get_chats(request):
    chats = ChatMessage.objects.all().order_by('-created_at')
    serializer = ChatMessageSerializer(chats, many=True)
    return Response(serializer.data, status=200)