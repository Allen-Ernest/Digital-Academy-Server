from django.db import models

class Assignment(models.Model):
    module = models.ForeignKey("modules.ClassModule", name="module", on_delete=models.CASCADE)
    assignment_title = models.CharField(name="assignment_title", max_length=254, null=False)
    assigment_instructions = models.CharField(name="assignment_instructions", max_length=254, null=False)
    attachmentURL = models.URLField(name="attachmentURL")
    issue_date = models.DateTimeField(nullable=False)
    
class AssignmentClass(models.Model):
    assignment = models.ForeignKey(Assignment, name="Assignment", blank=False)
    studentClass = models.ForeignKey("campus.Class", name='class', blank=False)
    submission_date = models.DateTimeField(nullable=False)
    
class GroupAssignment(Assignment):
    student_group = models.ForeignKey("student_groups.StudentGroup", name='student_group', blank=False)
    
class IndividualAssignment(Assignment):
    student = models.ForeignKey("users.StudentProfile", name='student', blank=False)
    
class AssignmentSubmission(models.Model):
    assignment = models.ForeignKey(Assignment, name="assignment")
    is_submitted = models.BooleanField(default=False, name="is_submitted")
    submission_time = models.DateTimeField(blank=False, name="submission_time")

class IndividualAssignmentSubmission(AssignmentSubmission):
    IndividualAssignment = models.ForeignKey(IndividualAssignment, name='individual_assignment', blank=False)
    
class GroupAssignmentSubmission(AssignmentSubmission):
    IndividualAssignment = models.ForeignKey(GroupAssignment, name='group_assignment', blank=False)