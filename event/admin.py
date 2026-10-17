from django.contrib import admin
from .models import Event,Contest
from import_export import resources
from import_export.admin import ImportExportModelAdmin

class Events(ImportExportModelAdmin):
    list_display = ('Event_Name','Event_Rich_Description','Event_Date','Event_State','Event_Link','Event_Poster')
    
class Contests(ImportExportModelAdmin):
    list_display = ('Contest_Name','Contest_Rich_Description','Contest_Date','Contest_State','Contest_Link','Contest_Poster')
    

admin.site.register(Event,Events)
admin.site.register(Contest,Contests)
