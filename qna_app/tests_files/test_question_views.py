from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from ..models import Question


class QuestionViewTests(APITestCase):
    def setUp(self):
        self.question = Question.objects.create(text="Test question?")

    def test_get_questions_list_success(self):
        response = self.client.get('/api/questions/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_question_success(self):
        data = {"text": "New question?"}
        response = self.client.post('/api/questions/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_question_detail_success(self):
        response = self.client.get(f'/api/questions/{self.question.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_question_detail_not_found(self):
        response = self.client.get('/api/questions/999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_question_success(self):
        response = self.client.delete(f'/api/questions/{self.question.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_question_not_found(self):
        response = self.client.delete('/api/questions/999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)