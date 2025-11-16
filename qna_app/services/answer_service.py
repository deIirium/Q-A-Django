from typing import Optional
from django.core.exceptions import ValidationError
from ..repositories.answer_repository import AnswerRepository
from ..repositories.question_repository import QuestionRepository
from ..models import Answer


class AnswerService:
    @staticmethod
    def get_answer(answer_id: int) -> Optional[Answer]:
        return AnswerRepository.get_by_id(answer_id)

    @staticmethod
    def create_answer(question_id: int, text: str, user_id: str) -> Answer:
        if not text or not text.strip():
            raise ValidationError("Текст ответа не может быть пустым")

        if not user_id or not user_id.strip():
            raise ValidationError("User ID не может быть пустым")

        question = QuestionRepository.get_by_id(question_id)
        if not question:
            raise ValidationError("Вопрос не существует")

        return AnswerRepository.create(question, text.strip(), user_id.strip())

    @staticmethod
    def delete_answer(answer_id: int) -> bool:
        return AnswerRepository.delete(answer_id)