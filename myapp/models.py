from django.db import models
from ckeditor.fields import RichTextField
import uuid
# Create your models here.
class HomeModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    profile_picture = models.ImageField(upload_to='home')
    title = RichTextField()
    introduction = RichTextField()
    description = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class AboutModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    experience = RichTextField()
    specialize = RichTextField()
    projects = RichTextField()
    about_me = RichTextField()
    description = RichTextField()
    tag = RichTextField()
    project_completed = RichTextField()
    project = RichTextField()
    Reviews = RichTextField()
    Client = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class ServiceModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    service_title = RichTextField()
    detail = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class PortfolioModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    title = RichTextField()
    description = RichTextField()
    image = models.ImageField(upload_to='portfolio')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class ResumeModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    title = RichTextField()
    description = RichTextField()
    logo = models.ImageField(upload_to='resume')
    title1 = RichTextField()
    description1 = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class PriceModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    title = RichTextField()
    grade = RichTextField()
    grade1 = RichTextField()
    grade2 = RichTextField()
    price = RichTextField()
    price1 = RichTextField()
    price2 = RichTextField()
    detail = RichTextField()
    detail1 = RichTextField()
    detail2= RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class BlogModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    title = RichTextField()
    date = RichTextField()
    image = models.ImageField(upload_to='blog')
    image1 = models.ImageField(upload_to='blog')
    image2 = models.ImageField(upload_to='blog')
    user = RichTextField()
    comment = RichTextField()
    description = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)