from django.db import models

class Campus(models.Model):
    name = models.CharField("campus_name", max_length=70, unique=True)
    location = models.CharField("campus_location", max_length=70)   
    
class Department(models.Model):
    department_name = models.CharField(name="department_name", max_length=254, blank=False)
    campus = models.ForeignKey(Campus, related_name='departments', on_delete=models.CASCADE)

class Program(models.Model):
    program_name = models.CharField(name="program_name", max_length=254, blank=False)
    duration = models.SmallIntegerField(name='program_duration', blank=False)
    department = models.ForeignKey(Department, name='department', related_name="programs", blank=False)
    
class Class(models.Modedl):
    class_name = models.CharField(name="class_name", max_length=254, blank=False)
    year = models.PositiveIntegerField(name='year_of_study', unique=True)
    program = models.ForeignKey(Program, related_name="classes", name='programs')