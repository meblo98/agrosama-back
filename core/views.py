from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Agriculteur, Ferme, Culture, Recommandation, AlerteMeteo, Feedback
from .serializers import *

class AgriculteurViewSet(viewsets.ModelViewSet):
    queryset = Agriculteur.objects.all()
    serializer_class = AgriculteurSerializer

class FermeViewSet(viewsets.ModelViewSet):
    queryset = Ferme.objects.all()
    serializer_class = FermeSerializer

class CultureViewSet(viewsets.ModelViewSet):
    queryset = Culture.objects.all()
    serializer_class = CultureSerializer

class RecommandationViewSet(viewsets.ModelViewSet):
    queryset = Recommandation.objects.all()
    serializer_class = RecommandationSerializer

class AlerteMeteoViewSet(viewsets.ModelViewSet):
    queryset = AlerteMeteo.objects.all()
    serializer_class = AlerteMeteoSerializer

class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
