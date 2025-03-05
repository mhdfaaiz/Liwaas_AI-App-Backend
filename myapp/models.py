from django.db import models

# Create your models here.
class ChatMessage(models.Model):
    user_input = models.TextField()
    bot_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Chat on {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"