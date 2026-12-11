from django.db import models
# from django.utils.translation import gettext_lazy as _


class Category(models.Model):
    parent = models.ForeignKey("self", verbose_name="parent",blank=True,null=True,on_delete=models.CASCADE)
    title = models.CharField("title",max_length=50)
    description = models.TextField("description",blank=True)
    avatar = models.ImageField("avatar",blank=True , upload_to="categories")
    is_enable = models.BooleanField("is enable",default=True)
    created_time = models.DateTimeField("created time",auto_now_add=True)
    update_time = models.DateTimeField("update time",auto_now=True)

    class Meta:
        db_table = "categories"
        verbose_name = "Category"
        verbose_name_plural = "Categories"

class Product(models.Model):
    pass


class File(models.Model):
    pass

