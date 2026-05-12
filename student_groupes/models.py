from django.db import models

class StudentGroup(models.Model):
    group_name = models.CharField(name='Group Name', blank=False) #should be unique at class level
    student_class = models.ForeignKey(blank=False)
    module = models.ForeignKey('modules.ClassModule', name="module", blank=False)
    max_size = models.PositiveIntegerField(blank=False)
    
class groupMember(models.Model):
    student = models.ForeignKey('users.StudentProfile', blank=False) #limited to only one per module
