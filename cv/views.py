from rest_framework.viewsets import ModelViewSet
from .models import CV
from .serializers import CVSerializer

class CVViewSet(ModelViewSet):
    queryset = CV.objects.all()
    serializer_class = CVSerializer
