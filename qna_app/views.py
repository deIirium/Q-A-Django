from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.exceptions import ValidationError
from .services.question_service import QuestionService
from .services.answer_service import AnswerService
from .serializers import QuestionSerializer, QuestionListSerializer, AnswerSerializer, AnswerCreateSerializer


@api_view(['GET'])
def get_questions(request):
    questions = QuestionService.get_all_questions()
    serializer = QuestionListSerializer(questions, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_question(request):
    serializer = QuestionSerializer(data=request.data)
    if serializer.is_valid():
        try:
            question = QuestionService.create_question(serializer.validated_data['text'])
            response_serializer = QuestionSerializer(question)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_question_detail(request, question_id):
    question = QuestionService.get_question_with_answers(question_id)
    if not question:
        return Response({'error': 'Question not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = QuestionSerializer(question)
    return Response(serializer.data)


@api_view(['DELETE'])
def delete_question(request, question_id):
    success = QuestionService.delete_question(question_id)
    if not success:
        return Response({'error': 'Question not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
def create_answer(request, question_id):
    serializer = AnswerCreateSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    try:
        answer = AnswerService.create_answer(
            question_id=question_id,
            text=serializer.validated_data['text'],
            user_id=serializer.validated_data['user_id']
        )
        response_serializer = AnswerSerializer(answer)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)
    except ValidationError as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_answer_detail(request, answer_id):
    answer = AnswerService.get_answer(answer_id)
    if not answer:
        return Response({'error': 'Answer not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = AnswerSerializer(answer)
    return Response(serializer.data)


@api_view(['DELETE'])
def delete_answer(request, answer_id):
    success = AnswerService.delete_answer(answer_id)
    if not success:
        return Response({'error': 'Answer not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response(status=status.HTTP_204_NO_CONTENT)