from django.db import models

class Module(models.Model):
    module_name = models.CharField(name='module_name', blank="False")
    module_code = models.CharField(name='module_code', unique=True, blank="False")
    department = models.ForeignKey('campus.Department', blank=False)
    
class ProgramModule(models.Model):
    MODULE_TYPE_OPTIONS = (
        ('core', 'Core'),
        ('fundamental', 'Fundamental'),
    )
    module = models.OneToOneField(Module, on_delete=models.CASCADE, blank=False)
    course = models.OneToOneField("campus.Course", on_delete=models.CASCADE)
    points = models.SmallIntegerField("module_points", blank=False)
    year = models.IntegerField(name="year", blank=False)
    semester = models.IntegerField(name="semester", blank=False)
    is_elective = models.BooleanField(name='is_elective', default=False)
    module_type = models.CharField(name='module_type', default='core', blank=False)
    
class ClassModule(models.Model):
    programModule = models.OneToOneField(ProgramModule, on_delete=models.CASCADE, blank=False)
    studentClass = models.ForeignKey("campus.Class", blank=False)
    instructor = models.ForeignKey("users.TeacherProfile", name="Instructor", blank=False)
