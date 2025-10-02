from django.db import models


# Create your models here.
class About(models.Model):
    name = models.CharField(max_length=255, unique=True)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(unique=True)
    content = models.TextField(unique=True)

    def __str__(self):
        return self.title


class Services(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.TextField()

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='static/img/team/')
    twitter = models.CharField()
    facebook = models.CharField()
    linkedin = models.CharField()
    instagram = models.CharField()

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to="static/img/")

    def __str__(self):
        return self.name



class Blog(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='static/img/')

    def __str__(self):
        return self.title


class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='static/img/',null=True)

    def __str__(self):
        return self.title


class Author(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='static/img/')

    def __str__(self):
        return self.name


class Comment(models.Model):
    name = models.CharField(max_length=255)
    comment = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    image=models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Recent(models.Model):
    image = models.ImageField(upload_to='static/img/')
    content = models.TextField()

    def __str__(self):
        return self.content


class Student(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    title = models.CharField(max_length=255, unique=True)
    subject = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.title + ' - ' + self.subject


class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    price = models.FloatField()

    def __str__(self):
        return f"Title: {self.title} - Price: {self.price} - Category: {self.category}"
