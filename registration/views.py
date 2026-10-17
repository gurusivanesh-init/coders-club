from django.shortcuts import render ,redirect,get_object_or_404,HttpResponseRedirect,HttpResponse

from event.models import Contest
from .models import Registration,Certification
from registration.forms import SignUpForm
from .forms import *
from reportlab.lib.colors import HexColor
from django.views.generic import (   
    CreateView,   
)
from django.contrib.auth.models import Group
from . import forms
from django.contrib import messages
from PyPDF2 import PdfFileWriter, PdfFileReader
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from django.http import FileResponse
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from tce_codersclub.settings import MEDIA_URL, BASE_DIR,STATIC_ROOT,MEDIA_ROOT,STATIC_URL,MEDIA_URL
import os
from django.contrib.auth import login
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from django.template.defaultfilters import date

def home(request):
    return render(request, 'registration/home.html')

def sign_up(request):
    form=forms.SignUpForm()
    if request.method =='POST':
        form=forms.SignUpForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data.get('email').lower()
            username=form.cleaned_data.get('username').upper()
            user=form.save()
            new_group,created=Group.objects.get_or_create(name=form.cleaned_data.get('department')+"("+form.cleaned_data.get('batch')+")")
            new_group.user_set.add(user)
            messages.success(request, f'Kindly Wait while your account gets verified')
            messages.success(request, f'You will get a mail once your account is verified')                    
            # login(request,user,backend='django.contrib.auth.backends.ModelBackend')
            # return redirect('/')
    return render(request,'sign_up.html',{
        'form':form
    })

class EventRegistration(CreateView):
    model = Registration
    template_name = 'registration/Registration.html'
    fields = ['Name','Reg_No','Email_id','Phone_No','Department','Event_Name']
    success_url = '/registration/event/'
    def form_valid(self, form):
        messages.success(self.request, f'Thank you for Registering our Event')
        return super().form_valid(form)
    
class ContestRegistration(CreateView):
    model = Registration
    template_name = 'registration/Registration.html'
    fields = ['Name','Reg_No','Email_id','Phone_No','Hacker_Rank_Username','Department','Event_Name']
    success_url = '/registration/contest/'
    def form_valid(self, form):

        messages.success(self.request, f'Thank you for Registering our Contest')
        messages.success(self.request, f'Check your mail for the contest link')
        return super().form_valid(form)

def pdf(pk,x): 
    response = HttpResponse(content_type='application/pdf')
    post = pk.first()
    name = str(post.Name)+ " - " +str(post.Reg_No)+ " - " + str(post.Event_Name) + ".pdf"
    response['Content-Disposition'] = 'attachment; filename=%s'%(name)
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    p.setFont("Helvetica-Bold", 30)
    p.setFillColor(HexColor(0x212B47))
    p.drawString((208-(8*len(str(post.Name)))+210), 300, str(post.Name))

    p.setFont("Helvetica", 12)
    p.drawString(115, 24.5, str(post.Reg_No))

    pdfmetrics.registerFont(TTFont('Vera','VeraBI.ttf'))
    p.setFont("Vera", 13)
    p.drawString((105-(4*len(str(post.Event_Name)))+245), 230, str(post.Event_Name))
  

    datee=Contest.objects.filter(Contest_Name=post.Event_Name).first().Contest_Date
    p.setFont("Vera", 13)
    p.drawString(538, 230, str(date(datee, 'd-M-Y')))
   

    p.showPage()
    p.save()    
    #370-580    
    buffer.seek(0)
    newPdf = PdfFileReader(buffer)
    pdf1 = buffer.getvalue()
    open('pdff.pdf', 'wb').write(pdf1)
    existingPdf = PdfFileReader(open(os.path.join(BASE_DIR,'registration/static/media/participation.pdf') , 'rb'))

    # if post.Event_Name == "February Coding Contest":
    #     existingPdf = PdfFileReader(open(os.path.join(BASE_DIR,'registration/static/media/feb.pdf') , 'rb'))
    
    # elif post.Event_Name == "March Coding Contest":
    #     existingPdf = PdfFileReader(open(os.path.join(BASE_DIR,'registration/static/media/march.pdf') , 'rb'))
    
    # elif post.Event_Name == "April Coding Contest":
    #     existingPdf = PdfFileReader(open(os.path.join(BASE_DIR,'registration/static/media/april.pdf') , 'rb'))
    
    # elif post.Event_Name == "May Coding Contest":
    #     existingPdf = PdfFileReader(open(os.path.join(BASE_DIR,'registration/static/media/may.pdf') , 'rb'))
    
    # elif post.Event_Name == "June Coding Contest":
    #     existingPdf = PdfFileReader(open(os.path.join(BASE_DIR,'registration/static/media/june.pdf') , 'rb'))
    
    output = PdfFileWriter()
    page = existingPdf.getPage(0)
    page.mergePage(newPdf.getPage(0))
    output.addPage(page)
    output.write(response)
    response.write(output)
    return response

def event_feedback(request):
    form = eventRegistrationUpdateForm()
    if request.method == 'POST':
        data = request.POST.copy()
        if(Registration.objects.filter(Reg_No=data['Reg_No'],Event_Name=data['Event_Name'])):
            reg_update=Registration.objects.filter(Reg_No=data['Reg_No'],Event_Name=data['Event_Name']).first()
            # reg_update.Attendance = True
            reg_update.Feedback=data['Feedback']
            reg_update.Suggestions=data['Suggestions']
            reg_update.save()
            messages.success(request, f'Thanks for your feedback!, We will get back to you, once certificate is ready!')
        else:
            messages.warning(request, f'Kindly Register and give your feedback!')
    return render(request, 'registration/feedback.html', {'form': form,'title': 'Event Feedback'})

def contest_feedback(request):
    form = contestRegistrationUpdateForm()
    if request.method == 'POST':
        data = request.POST.copy()
        if(Registration.objects.filter(Reg_No=data['Reg_No'],Event_Name=data['Event_Name'])):
            reg_update=Registration.objects.filter(Reg_No=data['Reg_No'],Event_Name=data['Event_Name']).first()
            # reg_update.Attendance = True
            reg_update.Feedback=data['Feedback']
            reg_update.Suggestions=data['Suggestions']
            reg_update.problem_solved=data['problem_solved']
            reg_update.save()
            messages.success(request, f'Thanks for your feedback!, We will get back to you, once certificate is ready!')
        else:
            messages.warning(request, f'Kindly Register and give your feedback!')
    return render(request, 'registration/feedback.html', {'form': form,'title': 'Contest Feedback'})

class CertificationCreateView(SuccessMessageMixin,CreateView):
    model = Certification
    template_name = 'registration/Certification.html'
    fields = ['Reg_No','Event_Name']
    success_url = '/certificate/'
    def form_valid(self, form):
        if(Registration.objects.filter(Reg_No=form.instance.Reg_No,Attendance=True,Event_Name=form.instance.Event_Name)):
            user_cert=Registration.objects.filter(Reg_No=form.instance.Reg_No,Attendance=True,Event_Name=form.instance.Event_Name)
            Certificate_No=user_cert.first().Certificate_No
            Certification.objects.create(
                Certificate_No=user_cert.first().Certificate_No, 
                Name=user_cert.first().Name,  
                Reg_No=user_cert.first().Reg_No, 
                Email_id=user_cert.first().Email_id,
                Event_Name=form.instance.Event_Name,
                Feedback=user_cert.first().Feedback,
                Suggestions=user_cert.first().Suggestions,
            )
            return pdf(user_cert , Certificate_No)
        messages.warning(self.request, f'Your Certificate is not Available, Kindly contact Contest Coordinator')
        return super().form_valid(form)
    
    
def error_404(request, exception):
    return render(request, 'registration/error.html', {'MEDIA_URL': MEDIA_URL}, status=404)

def error_500(request):
    return render(request, 'registration/error.html', {'MEDIA_URL': MEDIA_URL}, status=500)