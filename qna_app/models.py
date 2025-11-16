from django.db import models
from django.utils import timezone
from datetime import datetime


class Question(models.Model):
    id: int = models.AutoField(primary_key=True)
    text: str = models.TextField()
    created_at: datetime = models.DateTimeField(default=timezone.now)

    def __str__(self) -> str:
        return f"Question {self.id}"

    class Meta:
        db_table = 'questions'
        ordering = ['-created_at']


class Answer(models.Model):
    id: int = models.AutoField(primary_key=True)
    question: models.ForeignKey = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='answers'
    )
    user_id: str = models.CharField(max_length=255)
    text: str = models.TextField()
    created_at: datetime = models.DateTimeField(default=timezone.now)

    def __str__(self) -> str:
        return f"Answer {self.id}"

    class Meta:
        db_table = 'answers'
        ordering = ['-created_at']