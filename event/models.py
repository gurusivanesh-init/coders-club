from django.db import models
from datetime import datetime  
from ckeditor.fields import RichTextField

class Event(models.Model):
    Event_Poster=models.URLField(blank=True, null=True)
    Event_Name=models.CharField(max_length=100)
    Event_Description=models.TextField(blank=True,null=True)
    Event_Rich_Description=RichTextField(blank=True,null=True)
    Event_Link=models.URLField(max_length = 200)
    Event_Date=models.DateTimeField(default=datetime.now)
    Event_State=models.BooleanField(default=True)
    def __str__(self):
        return self.Event_Name


class Contest(models.Model):
    Contest_Poster=models.URLField(blank=True, null=True)
    Contest_Name=models.CharField(max_length=100)
    Contest_Description=models.TextField(blank=True,null=True)
    Contest_Rich_Description=RichTextField(blank=True,null=True)
    Contest_Link=models.URLField(max_length = 200)
    Contest_Date=models.DateTimeField(default=datetime.now)
    Contest_State=models.BooleanField(default=True)
    def __str__(self):
        return self.Contest_Name