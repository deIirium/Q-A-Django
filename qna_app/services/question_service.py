from typing import List, Optional
from django.core.exceptions import ValidationError
from ..repositories.question_repository import QuestionRepository
from ..models import Question


class QuestionService:
    @staticmethod
    def get_all_questions() -> List[Question]:
        return QuestionRepository.get_all()

    @staticmethod
    def get_question_with_answers(question_id: int) -> Optional[Question]:
        return QuestionRepository.get_by_id(question_id)

    @staticmethod
    def create_question(text: str) -> Question:
        if not text or not text.strip():
            raise ValidationError("Текст вопроса не может быть пустым")
        return QuestionRepository.create(text.strip())

    @staticmethod
    def delete_question(question_id: int) -> bool:
        return QuestionRepository.delete(question_id)