from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва кафедри")
    head = models.CharField(max_length=200, verbose_name="Завідувач кафедри")

    def __str__(self):
        return self.name

class Program(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва програми")
    code = models.CharField(max_length=50, verbose_name="Код")
    description = models.TextField(verbose_name="Опис")
    coordinator_name = models.CharField(max_length=200, verbose_name="Імʼя координатора набору")
    coordinator_contact = models.CharField(max_length=200, verbose_name="Контакт координатора")
    graduate_department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="programs", verbose_name="Випускова кафедра")

    def short_description(self):
        return " ".join(self.description.split()[:50])

    def __str__(self):
        return self.name

class Discipline(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва дисципліни")
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name="disciplines", verbose_name="Спеціальність")

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=200, verbose_name="ПІБ викладача")
    position = models.CharField(max_length=200, verbose_name="Посада")
    degree = models.CharField(max_length=200, verbose_name="Ступінь")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="teachers", verbose_name="Кафедра")

    def __str__(self):
        return self.name

class MainPageContent(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Текст головної сторінки")

    def __str__(self):
        return self.title