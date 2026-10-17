from django.contrib import admin
from .models import Registration,Certification
from import_export import resources
from import_export.admin import ImportExportModelAdmin

class Registrations(ImportExportModelAdmin):
    list_display = ('Name','Reg_No','Attendance','Email_id','Event_Name','Department')
    search_fields = (
        "Name",
    )
    list_filter = ('Event_Name', 'Attendance') 
class Certifications(ImportExportModelAdmin):
    list_display = ('Certificate_No','Name','Reg_No','Email_id','Event_Name','Feedback','Suggestions')

admin.site.register(Registration,Registrations),
admin.site.register(Certification,Certifications),
