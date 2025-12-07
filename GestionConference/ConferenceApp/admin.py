from django.contrib import admin
from .models import Conference, Submission

admin.site.site_header = "Conference Management Admin"
admin.site.site_title = "Conference Dashboard"
admin.site.index_title = "Welcome to Conference Management Admin Panel"

# Tabular inline
class SubmissionInline(admin.TabularInline):
    model = Submission # Model to be displayed inline
    extra = 1 # Number of extra forms to display
    readonly_fields = ('submission_id',) # Make fields read-only
    fieldsets = (
        ("General Information", {
            'fields': ('submission_id', 'user_id', 'title', 'status')
        }),
    )


@admin.register(Conference)
class AdminPerso(admin.ModelAdmin):
    list_display = ('name', 'theme', 'conference_id', 'start_date', 'end_date')
    ordering = ('-start_date',)
    list_filter = ('theme', 'start_date')
    search_fields = ('name',)
    fieldsets = (
        ("Information générale", {
            'fields': ('conference_id', 'name', 'description', 'theme')
        }),
        ("Logistique", {
            'fields': ('location', 'start_date', 'end_date')
        }),
    )
    readonly_fields = ('conference_id',)
    date_hierarchy = 'start_date'

    def duration(self, obj):
        return (obj.end_date - obj.start_date).days
    inlines = [SubmissionInline] 

@admin.action(description='Mark selected submissions as payed')
def mark_as_payed(modeladmin, request, queryset):
    queryset.update(payed=True)
@admin.action(description='Mark selected submissions as accepted')
def mark_as_accepted(modeladmin, request, queryset):
    queryset.update(status='accepted')


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'get_user', 'get_conference', 'submission_date', 'payed', 'short_abstract')

    def short_abstract(self, obj):
        return (obj.abstract[:50] + '...') if len(obj.abstract) > 50 else obj.abstract
    short_abstract.short_description = 'Abstract (court)'

    def get_user(self, obj):
        return obj.user_id.username
    get_user.short_description = 'Auteur' 

    def get_conference(self, obj):
        return obj.conference_id.name
    get_conference.short_description = 'Conférence'

    list_filter = ('status', 'payed', 'conference_id', 'submission_date')
    search_fields = ('title', 'keywords', 'user_id__username')
    list_editable = ('status', 'payed')

    fieldsets = (
        ("Infos générales", {
            'fields': ('submission_id', 'title', 'abstract', 'keywords')
        }),
        ("Fichier et conférence", {
            'fields': ('papier', 'conference_id')
        }),
        ("Suivi", {
            'fields': ('status', 'payed', 'submission_date', 'user_id')
        }),
    )

    readonly_fields = ('submission_id', 'submission_date')
    ordering = ('-submission_date',)
    list_per_page = 20
    actions = [mark_as_payed , mark_as_accepted]