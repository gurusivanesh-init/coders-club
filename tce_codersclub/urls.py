"""tce_codersclub URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from registration import views as registration_views
from event import views as event_views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.urls import path ,include
from django.views.generic import RedirectView
from machina import urls as machina_urls
admin.site.site_header = ' TCE Coders Club Dashboard'                  
admin.site.index_title = 'Admin'                
admin.site.site_title = ' TCE Coders Club'


from django.contrib import admin


# Need to import this since auth models get registered on import.
import django.contrib.auth.admin
import django.contrib.auth.models
from django.contrib import auth
from django.conf.urls import handler404, handler500, handler403, handler400




urlpatterns = [
    path('',event_views.home, name='home'),
    path('events/',event_views.events,name='events'),
    path('contests/',event_views.contests,name='contests'),
    path('admin/', admin.site.urls),
    path('registration/event/', registration_views.EventRegistration.as_view(extra_context = {'title': 'Event Registration'}), name='Event_Registration'),
    path('feedback/event/', registration_views.event_feedback, name='event_feedback'),
    path('registration/contest/', registration_views.ContestRegistration.as_view(extra_context = {'title': 'Contest Registration'}), name='Contest_Registration'),
    path('feedback/contest/', registration_views.contest_feedback, name='contest_feedback'),
    path('certificate/', registration_views.CertificationCreateView.as_view(extra_context = {'title': 'Certificate'}), name='certificate'),
    path('certificate/pdf', registration_views.pdf, name='certificate-pdf'),
    path('forum/', include(machina_urls),name='forum'),

    path('sign-in/',auth_views.LoginView.as_view(template_name="sign_in.html"),name='signin'),
    path('accounts/login/',auth_views.LoginView.as_view(template_name="sign_in.html"),name='signin'),
    path('sign-out/',auth_views.LogoutView.as_view(next_page="/")),
    path('sign-up/',registration_views.sign_up),
    path('password-reset/',
         auth_views.PasswordResetView.as_view(
             template_name='password_reset.html'
         ),
         name='password_reset'),
    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='password_reset_done.html'
         ),
         name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='password_reset_confirm.html'
         ),
         name='password_reset_confirm'),
    path('password-reset-complete/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='password_reset_complete.html'
         ),
         name='password_reset_complete'), 

]+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
    
    
handler400 = registration_views.error_404
handler403 = registration_views.error_404
handler404 = registration_views.error_404
handler500 = registration_views.error_500
