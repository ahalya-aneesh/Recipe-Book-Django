from django.db import models

# Create your models here.
class register_tb(models.Model):
    username = models.CharField(max_length= 50,default='')
    Email = models.CharField(max_length=50,default='')
    password= models.CharField(max_length= 50,default='')
    cnfrm_password= models.CharField(max_length= 50,default='')

class recipe_tb(models.Model):
    Recipe_Name = models.CharField(max_length= 50,default='')
    Image = models.ImageField(upload_to ='image',default='')
    ingredients = models.TextField(default ='')
    description = models.TextField(default ='')
    user_id=models.ForeignKey(register_tb,on_delete = models.CASCADE,null=True)
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name