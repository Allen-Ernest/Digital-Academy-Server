from django.db import models

class Session(models.Model):
    date_scheduled = models.DateTimeField(blank=False)
    recordable = models.BooleanField(name="is_recordable", default=True, blank=False)
    
class GroupPresentation(Session):
    student_group = models.ForeignKey('student_groups.StudentGroup', blank=False)
    
class IndividualPresentation(Session):
    student = models.ForeignKey('users.StudentProfile', blank=False)

class GroupDiscussion(Session):
    student_group = models.ForeignKey("student_groupes.StudentGroup", name="StudentGroup", blank=False)
    

#TODO: Security features
#TODO: UUID over incremental primary keys
#TODO: CSRF tokens
#TODO: Special Characters filtration

#TODO: Whatsapp can be integrated to the system for quick notifications to individual users & groups