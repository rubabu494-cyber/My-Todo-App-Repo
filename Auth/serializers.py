from rest_framework import serializers  
from Auth.models import User    
class userSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name','password']