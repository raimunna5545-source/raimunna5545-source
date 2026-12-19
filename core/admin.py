from django.contrib import admin

# Register your models here.
from .models import Worker, Contractor

admin.site.register(Worker)
admin.site.register(Contractor)
