from typing import Optional
from ..models import Answer, Question


class AnswerRepository:
    @staticmethod
    def get_by_id(answer_id: int) -> Optional[Answer]:
        try:
            return Answer.objects.get(id=answer_id)
        except Answer.DoesNotExist:
            return None

    @staticmethod
    def create(question: Question, text: str, user_id: str) -> Answer:
        return Answer.objects.create(
            question=question,
            text=text,
            user_id=user_id
        )

    @staticmethod
    def delete(answer_id: int) -> bool:
        try:
            answer = Answer.objects.get(id=answer_id)
            answer.delete()
            return True
        except Answer.DoesNotExist:
            return False