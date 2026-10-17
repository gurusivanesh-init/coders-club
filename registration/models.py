from django.db import models
from django.utils import timezone
from django.urls import reverse

class Registration(models.Model):
    STATUS_CHOICES = (
        ('January Coding Contest', 'January Coding Contest'),
        ('February Coding Contest', 'February Coding Contest'),
        ('March Coding Contest', 'March Coding Contest'),
        ('April Coding Contest', 'April Coding Contest'),
        ('May Coding Contest', 'May Coding Contest'),
        ('June Coding Contest', 'June Coding Contest'),
        ('July Coding Contest', 'July Coding Contest'),
        ('August Coding Contest', 'August Coding Contest'),
        ('November Coding Contest','November Coding Contest'),
        ('Ctrl-Alt-Code','Ctrl-Alt-Code')
    )
    dept_choices = (
        ('Computer Science and Engineering ', 'Computer Science and Engineering '),
        ('Computer Science and Business Systems ', 'Computer Science and Business Systems '),
        ('Information Technology', 'Information Technology'),
        ('Electronics and Communication Engineering', 'Electronics and Communication Engineering'),
        ('Data Science', 'Data Science'),
        ('Master of Computer Applications', 'Computer Applications'),
        ('Electrical and Electronics Engineering', 'Electrical and Electronics Engineering'),
        ('Mechanical Engineering', 'Mechanical Engineering'),
        ('Mechatronics', 'Mechatronics'),
        ('Civil Engineering', 'Civil Engineering'),
    )
    Certificate_No=models.CharField(max_length=30,null=True,blank=True)
    Name = models.CharField(null=True,max_length=50)
    Reg_No = models.CharField(null=True,max_length=10,help_text='All Capital letter (ex 19C000 (C) should capital)')
    Department = models.CharField(max_length=50,choices=dept_choices,default='Computer Science and Engineering', null=True)
    Email_id = models.CharField(null=True,max_length=50,help_text='Use only College Mail ID ( @student.tce.edu )')
    Phone_No = models.CharField(null=True,max_length=50)
    Hacker_Rank_Username = models.CharField(null=True,max_length=50)
    Attendance=models.BooleanField(null=True,default=False)
    Event_Name = models.CharField(max_length=100,choices=STATUS_CHOICES,default='Ctrl-Alt-Code', null=True)
    Feedback = models.TextField(null=True,blank=True)
    Suggestions= models.CharField(max_length=500,null=True,verbose_name="What were your key take away from this event?",blank=True)
    problem_solved = models.IntegerField(null=True, verbose_name="No of Problems Attempted",blank=True)
    contest_link=models.URLField(max_length = 200,default='https://www.hackerrank.com/ctrl-alt-code')
    
class Certification(models.Model):
    STATUS_CHOICES = (
        ('January Coding Contest', 'January Coding Contest'),
        ('February Coding Contest', 'February Coding Contest'),
        ('March Coding Contest', 'March Coding Contest'),
        ('April Coding Contest', 'April Coding Contest'),
        ('May Coding Contest', 'May Coding Contest'),
        ('June Coding Contest', 'June Coding Contest'),
        ('July Coding Contest', 'July Coding Contest'),
        ('August Coding Contest', 'August Coding Contest'),
        ('September Coding Contest', 'September Coding Contest'),
        ('October Coding Contest', 'October Coding Contest'),
        ('November Coding Contest','November Coding Contest'),
        ('December Coding Contest','December Coding Contest'),
        ('Ctrl-Alt-Code','Ctrl-Alt-Code')
        
    )
    Certificate_No=models.CharField(max_length=30,null=True,blank=True)
    Name = models.CharField(null=True,max_length=50)
    Reg_No = models.CharField(null=True,max_length=10,help_text='All Capital letter (ex 19C000 (C) should capital)')
    Email_id = models.CharField(null=True,max_length=50,help_text='Use only College Mail ID ( @student.tce.edu )')
    Event_Name = models.CharField(max_length=100,choices=STATUS_CHOICES,default='Ctrl-Alt-Code', null=True,verbose_name="Event/Contest Name")
    Feedback = models.TextField(null=True)
    Suggestions=models.CharField(null=True,max_length=50,verbose_name="Suggestions for improvement")
    class Meta:
        ordering = ('-Certificate_No',)
        
