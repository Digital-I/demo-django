from django.contrib import admin

from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'contact', 'message')
    list_editable = ('status',)
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
