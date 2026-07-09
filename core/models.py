from django.db import models


class TaskLog(models.Model):
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'[{self.created_at}] {self.message}'
