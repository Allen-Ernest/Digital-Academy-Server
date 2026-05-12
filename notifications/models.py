from django.db import models

#system notifications
#teacher -> student notifications
#student -> teacher notifications
#admin -> teacher notifications
#admin -> student notifications
#CR -> teacher notifications
#CR -> students notifications

class Notification(models.Model):
    title = models.CharField(name='notification_title', blank=False, max_length=50)
    description = models.CharField(name='notification_description', blank=False, max_length=254)
    attachment = models.URLField(name='notification_attachment')

class SystemUserNotification(Notification):
    pass
    
class SystemBroadCastNotification(Notification):
    pass
    
class TeacherStudentNotification(Notification):
    pass

class StudentGroupNotifications(Notification):
    pass

class TeacherClassNotification(Notification):
    pass

#assignment submission notifications
#performance stats
    
