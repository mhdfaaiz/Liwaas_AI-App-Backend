from django.urls import path
from .views import save_chat, get_chats

urlpatterns = [
    path('save_chat/', save_chat, name='save_chat'),
    path('get_chats/', get_chats, name='get_chats'),
]
