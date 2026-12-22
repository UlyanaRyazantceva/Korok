from django.db import models

class User(models.Model):
    class Role(models.TextChoices):
        USER = 'user', 'user'
        ADMIN = 'admin', 'admin'
    login = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=150)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    email = models.EmailField(max_length=150, unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.USER)
    class Meta:
        db_table = 'users'

class Application(models.Model):
    class Payment(models.TextChoices):
        CASH = 'Наличными', 'Наличными'
        PHONE = 'По номеру телефона', 'По номеру телефона'
    class Status(models.TextChoices):
        NEW = 'Новая', 'Новая'
        IN_PROGRESS = 'Идет обучение', 'Идет обучение'
        DONE = 'Обучение завершено', 'Обучение завершено'
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=150)
    start_date = models.DateField()
    payment = models.CharField(max_length=30, choices=Payment.choices, default=Payment.CASH)
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.NEW)
    class Meta:
        db_table = 'applications'
