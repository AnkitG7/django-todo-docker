from django.contrib import admin
from .models import Todo
# Register your models here.


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    # list_display = ('id','title','priority','completed','created_at')
    list_display = ('title', 'user', 'priority', 'completed', 'created_at')
    list_editable = ('completed',)
    list_filter = ('priority','completed')
    search_fields = ('title','description')
    ordering = ('-created_at',)
