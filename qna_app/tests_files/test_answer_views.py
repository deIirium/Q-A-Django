from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from ..models import Question, Answer


class AnswerViewTests(APITestCase):
    def setUp(self):
        self.question = Question.objects.create(text="Test question?")
        self.answer = Answer.objects.create(
            question=self.question,
            text="Test answer",
            user_id="user123"
        )

    def test_create_answer_success(self):
        data = {"text": "New answer", "user_id": "user456"}
        response = self.client.post(f'/api/questions/{self.question.id}/answers/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_answer_nonexistent_question(self):
        data = {"text": "New answer", "user_id": "user456"}
        response = self.client.post('/api/questions/999/answers/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_answer_detail_success(self):
        response = self.client.get(f'/api/answers/{self.answer.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_answer_detail_not_found(self):
        response = self.client.get('/api/answers/999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_answer_success(self):
        response = self.client.delete(f'/api/answers/{self.answer.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_answer_not_found(self):
        response = self.client.delete('/api/answers/999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)