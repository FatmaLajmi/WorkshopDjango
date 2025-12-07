from django.contrib import admin
from .models import Session

admin.site.site_header = "Conference Management Admin"
admin.site.site_title = "Conference Dashboard"
admin.site.index_title = "Welcome to Conference Management Admin Panel"


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('title', 'topic', 'conference', 'session_day', 'room', 'start_time', 'end_time', 'duration')
    ordering = ('-session_day', 'start_time')
    list_filter = ('conference', 'topic', 'session_day', 'room')
    search_fields = ('title', 'topic', 'conference__name', 'room')

    fieldsets = (
        ("Informations générales", {
            'fields': ('session_id', 'title', 'topic', 'conference')
        }),
        ("Détails logistiques", {
            'fields': ('room', 'session_day', 'start_time', 'end_time')
        }),
        ("Métadonnées", {
            'fields': ('created_at', 'updated_at')
        }),
    )

    readonly_fields = ('session_id', 'created_at', 'updated_at')

    date_hierarchy = 'session_day'
    list_per_page = 20

    def duration(self, obj):
        """Calcule la durée de la session en minutes."""
        if obj.start_time and obj.end_time:
            delta = obj.end_time - obj.start_time
            return f"{int(delta.total_seconds() // 60)} min"
        return "-"
    duration.short_description = "Durée"
