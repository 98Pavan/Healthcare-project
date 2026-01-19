from django.contrib import admin
from .models import Profile, LoginActivity

# -----------------------------
# Profile Admin
# -----------------------------
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'gender', 'purpose')
    search_fields = ('user__username', 'phone', 'gender')

# -----------------------------
# Login Activity Admin
# -----------------------------
@admin.register(LoginActivity)
class LoginActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'ip_address', 'user_agent', 'login_time')
    list_filter = ('login_time',)
    search_fields = ('user__username', 'ip_address')
    ordering = ('-login_time',)
