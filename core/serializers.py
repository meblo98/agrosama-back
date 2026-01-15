from rest_framework import serializers
from .models import Agriculteur, Ferme, Culture, Recommandation, AlerteMeteo, Feedback, User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'role')


class AgriculteurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agriculteur
        fields = '__all__'

class FermeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ferme
        fields = '__all__'

class CultureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Culture
        fields = '__all__'

class RecommandationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recommandation
        fields = '__all__'

class AlerteMeteoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AlerteMeteo
        fields = '__all__'

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = '__all__'
