from rest_framework import serializers
from typing import List
from .models import Question, Answer


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'question_id', 'user_id', 'text', 'created_at']
        read_only_fields = ['id', 'question_id', 'created_at']


class QuestionSerializer(serializers.ModelSerializer):
    answers: List[AnswerSerializer] = AnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'created_at', 'answers']
        read_only_fields = ['id', 'created_at', 'answers']


class QuestionListSerializer(serializers.ModelSerializer):
    answers_count: int = serializers.IntegerField(read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'created_at', 'answers_count']


class AnswerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['text', 'user_id']

    def validate_text(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError("Текст ответа не может быть пустым")
        return value.strip()

    def validate_user_id(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError("User ID не может быть пустым")
        return value.strip()