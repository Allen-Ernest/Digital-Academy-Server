from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.base_user import BaseUserManager
from django.core.exceptions import ValidationError

class CustomUserManager(BaseUserManager):
    def create_user(self, identifier, password, **extra_fields):
        if not identifier:
            raise ValueError("Users must have an identifier")
        
        extra_fields.setdefault("username", identifier)
        
        user = self.model(identifier=identifier, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, identifier, password, **extra_fields):
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_staff", True)
        
        return self.create_user(identifier, password, **extra_fields)
    
class User(AbstractUser):
    ROLE_CHOICES = (("student", "Student"), ("admin", "Admin"), ("teacher", "Teacher"))
    first_name = models.CharField("first_name", max_length=50, blank=False)
    middle_name = models.CharField("middle_name", max_length=50, blank=True, default='')
    last_name = models.CharField("last_name", max_length=50, blank=False)
    email = models.EmailField("email", max_length=254, unique=True, blank=False)
    role = models.CharField("Role", choices=ROLE_CHOICES, max_length=30, blank=False)
    phone = models.CharField("phone", max_length=30, blank=False, unique=True)
    
    identifier = models.CharField("identifier", max_length=100, unique=True)
    
    USERNAME_FIELD = 'identifier'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'email', 'phone', 'role']
    
    objects = CustomUserManager()
    
    @classmethod
    def create_student(cls, registration_number, password, **user_fields):
        user = cls.objects.create_user(
            identifier=str(registration_number),
            password=password,
            role='student',
            **user_fields
        )
        StudentProfile.objects.create(user=user, registration_number=registration_number)
        return user
    
    @classmethod
    def create_staff(cls, check_num, role, password, **user_fields):
        if role not in ('admin', 'teacher'):
            raise ValueError(f"Invalid staff role: {role}")
        user = cls.objects.create_user(
            identifier=str(check_num),
            password=password,
            role=role,
            **user_fields
        )
        profile_model = AdminProfile if role == 'admin' else TeacherProfile
        profile_model.objects.create(user=user, check_num=check_num)
        return user
    
class AdminProfile(models.Model):
    ADMIN_TYPE = (
        ("super_admin", "Super Admin"),
        ("admin", "Admin"),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="admin_profile")
    check_num = models.BigIntegerField("check_num", unique=True, blank=False)
    admin_type = models.CharField("admin_type", choices=ADMIN_TYPE, max_length=30, blank=False, default="admin")
    
    def clean(self):
        if self.user.role != 'admin' : raise ValidationError("Only a admins with role 'admin' are allowed")
        
    def save(self, *args, **kwargs):
        if self.admin_type == "super_admin":
            self.user.is_superuser = True
            self.user.is_staff = True
            self.full_clean()
            self.user.identifier = str(self.check_num)
            self.user.save()
        super().save(*args, **kwargs)
        
class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="teacher_profile")
    check_num = models.BigIntegerField("check_num", unique=True, blank=False)
    
    def clean(self):
        if self.user.role != 'teacher' : raise ValidationError("Only a teachers with role 'teacher' are allowed")
        
    def save(self, *args, **kwargs):
        self.full_clean()
        self.user.identifier = str(self.check_num)
        self.user.save()
        super().save(*args, **kwargs)
        
class StudentProfile(models.Model):
    REGISTRATION_CHOICES = (
        ("registered", "Registered"),
        ("unregistered", "Unregistered"),
        ("partially registered", "Partially Registered"),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    registration_number = models.BigIntegerField("reg_num", unique=True, blank=False)
    student_class = models.ForeignKey('campus.Class', blank=False, on_delete=models.CASCADE)
    is_representative = models.BooleanField(name='is_representative', default=False, blank=False) #assigned by admin
    registration_status = models.CharField('registration_status', blank=False, choices=REGISTRATION_CHOICES, max_length=30)
    
    def clean(self):
        if self.user.role != 'student' : raise ValidationError("Only a students with role 'student' are allowed")
        
    def save(self, *args, **kwargs):
        self.full_clean()
        self.user.identifier = str(self.registration_number)
        self.user.save()
        super().save(*args, **kwargs)
