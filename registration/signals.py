import email
from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib.auth.models import User
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from registration.models import Registration
from event.models import Contest,Event 

from django.template import Context
from django.template.loader import get_template

@receiver(post_save,sender=Registration)
def send_contest_email(sender,instance,created,**kwargs):
    if created and instance.Email_id:
        body=render_to_string(
            'ctrl_alt_code.html',
            {
                'name':instance.Name,
                'cname':instance.Event_Name,
                'link' : instance.contest_link
            }
        )
        # body = get_template("ctrl_alt_code.html").render(
            
        #         {
        #             'name':instance.Name,
        #             'cname':instance.Event_Name,
        #             'link' : instance.contest_link
        #             }
                    
        # )
        
        # send_mail(
        #     'TCE '+instance.Event_Name+' Contest',
        #     body,
        #     settings.DEFAULT_FROM_EMAIL,
        #     [instance.Email_id],
        #     fail_silently=False,
        #     content_subtype = "html"
        # )

        mail = EmailMessage(
        subject='TCE '+instance.Event_Name+' Contest',
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[instance.Email_id],
        reply_to=["subash21annadurai@gmail.com"],
    )
    mail.content_subtype = "html"
    return mail.send()

@receiver(post_save,sender=Contest)
def send_new_contest_email(sender,instance,created,**kwargs):
    user_list=[p.email for p in User.objects.all()]
    if created and instance.Contest_State:
        body=render_to_string(
            'new_contest_mail.html',
            {
                'cname':instance.Contest_Name,
                'link' : instance.Contest_Link,
                'date':instance.Contest_Date
            }
        )
        # send_mail(
        #     instance.Contest_Name+' At TCE Coders Club',
        #     body,
        #     settings.DEFAULT_FROM_EMAIL,
        #     user_list,
        #     fail_silently=False,
        # )
        email=EmailMessage(
            instance.Contest_Name+' At TCE Coders Club',
            body,
            settings.DEFAULT_FROM_EMAIL,
            ['subash21annadurai@gmail.com'],
            user_list,
            reply_to=['tcecodersclub@gmail.com']
            )
        # email.content_subtype="html"
        email.send(fail_silently=True)

@receiver(post_save,sender=Event)
def send_new_event_email(sender,instance,created,**kwargs):
    user_list=[p.email for p in User.objects.all()]
    if created and instance.Event_State:
        body=render_to_string(
            'new_event_mail.html',
            {
                'cname':instance.Event_Name,
                'link' : instance.Event_Link,
                'date':instance.Event_Date
            }
        )
        email=EmailMessage(
            instance.Event_Name+' At TCE Coders Club',
            body,
            settings.DEFAULT_FROM_EMAIL,
            ['subash21annadurai@gmail.com'],
            user_list,
            reply_to=['tcecodersclub@gmail.com']
            )
        # email.content_subtype="html"
        email.send(fail_silently=True)

@receiver(post_save,sender=User)
def send_welcome_email(sender,instance,created,**kwargs):
    if created and instance.email:
        body=render_to_string(
                'verified_template.html',
                {
                    'name':instance.get_full_name(),
                    'username':instance.get_username()
                }
            )
        send_mail(
                'TCE Coders Club Account Verified',
                body,
                settings.DEFAULT_FROM_EMAIL,
                [instance.email],
                fail_silently=False,)
            
# @receiver(pre_save, sender=User)
# def pre_save_user(sender, instance:User, **kwargs): 
    
#     if not instance._state.adding:
#         previous=User.objects.get(id=instance.id)
#         if instance.is_active and instance.email and not previous.is_active:
#             body=render_to_string(
#                 'verified_template.html',
#                 {
#                     'name':instance.get_full_name(),
#                     'username':instance.get_username()
#                 }
#             )
#             send_mail(
#                 'TCE Coders Club Account Verified',
#                 body,
#                 settings.DEFAULT_FROM_EMAIL,
#                 [instance.email],
#                 fail_silently=False,)        

# User Verification 
# @receiver(post_save, sender=User)
# def default_to_non_active(sender, instance, created, **kwargs):
#     if created and not instance.is_superuser:
#         instance.is_active = False
#         instance.save()