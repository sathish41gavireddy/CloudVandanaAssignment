from django.contrib import admin
from .models import UserProfile
# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_diplay=('ROLE_CHOICES','user','role','skills','hourly_rate','availability')

admin.site.register(UserProfile,UserAdmin)
