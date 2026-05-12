from django.db import models

class Quiz(models.Model):
    QUIZZ_TYPE = (("open_test", "Open_Test"), ("closed_test", "closed_Test"))
    
    quiz_name = models.CharField(name='quiz_name') #class_name-quiz 1, quiz 2 ... quiz n
    type = models.CharField(name='quiz_type', blank=False, choices=QUIZZ_TYPE, default="closed_test")
    marks = models.FloatField(name='marks', blank=False, blank=False) #size shouldn't exceed 60.0
    #duration
    #date
    #class

class QuizQuestion(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, blank=False)
    marks = models.FloatField() #shouldn't exceed quiz marks
    question_text = models.CharField(max_length=254) #practically question text may_exceed 254 characters

class MultipleChoiceQuestion(QuizQuestion):
    image_url = models.URLField()
    
class MultipleChoiceOptions(models.Model):
    question_text = models.CharField(max_length=254)

class TrueFalseQuestion(QuizQuestion):
    OPTIONS = (
        (True, 'True'), 
        (False, 'False')
    )
    
    answer = models.BooleanField(choices=OPTIONS)
    
class ExplanationQuestion(models.Model):
    pass
#explanation questions
#listing questions
#list & explain questions
    #TODO: system can finally display quiz answers after submission
    #TODO: Quiz can be reviewed incase of any complaints