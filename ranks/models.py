from django.db import models
from django_mongodb_backend.fields import ObjectIdField
from django_mongodb_backend.models import EmbeddedModel


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length = 100)
    description = models.TextField()
    logo = models.TextField()

    class Meta:
        db_table = "categories"

    def __str__(self):
        return self.name

    def to_dict(self):
        return {
            '_id': str(self.id),
            'name': self.name,
            'description': self.description,
            'logo': self.logo
        }
