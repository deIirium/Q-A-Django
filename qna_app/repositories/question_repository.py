from typing import List, Optional
from ..models import Question


class QuestionRepository:
    @staticmethod
    def get_all() -> List[Question]:
        return list(Question.objects.all())

    @staticmethod
    def get_by_id(question_id: int) -> Optional[Question]:
        try:
            return Question.objects.prefetch_related('answers').get(id=question_id)
        except Question.DoesNotExist:
            return None

    @staticmethod
    def create(text: str) -> Question:
        return Question.objects.create(text=text)

    @staticmethod
    def delete(question_id: int) -> bool:
        try:
            question = Question.objects.get(id=question_id)
            question.delete()
            return True
        except Question.DoesNotExist:
            return False