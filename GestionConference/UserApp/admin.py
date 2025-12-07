from django.contrib import admin
from .models import User, OrganizingCommittee

admin.site.site_header = "Conference Management Admin"
admin.site.site_title = "Conference Dashboard"
admin.site.index_title = "Welcome to Conference Management Admin Panel"


# -------- INLINE DEFINITION --------
class OrganizingCommitteeInline(admin.TabularInline):
    model = OrganizingCommittee   # The model related to User
    extra = 1                     # Show one empty form for new entries
    readonly_fields = ('created_at', 'updated_at')  # Prevent editing these
    fieldsets = (
        ("Informations sur le comité", {
            'fields': ('conference', 'commitee_role', 'date_joined')
        }),
    )


# -------- USER ADMIN --------
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'username', 'first_name', 'last_name', 'email', 'role', 'affiliation', 'nationality', 'created_at')
    ordering = ('-created_at',)
    list_filter = ('role', 'nationality', 'created_at')
    search_fields = ('user_id', 'username', 'first_name', 'last_name', 'email', 'affiliation', 'nationality')

    fieldsets = (
        ("Informations générales", {
            'fields': ('user_id', 'username', 'first_name', 'last_name', 'email')
        }),
        ("Détails professionnels", {
            'fields': ('affiliation', 'nationality', 'role')
        }),
        ("Métadonnées", {
            'fields': ('created_at', 'updated_at')
        }),
        ("Permissions", {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
    )

    readonly_fields = ('user_id', 'created_at', 'updated_at')
    list_per_page = 20

    # Add inline here 👇
    inlines = [OrganizingCommitteeInline]


# -------- ORGANIZING COMMITTEE ADMIN --------
@admin.register(OrganizingCommittee)
class OrganizingCommitteeAdmin(admin.ModelAdmin):
    list_display = ('user', 'conference', 'commitee_role', 'date_joined', 'created_at')
    ordering = ('-date_joined',)
    list_filter = ('commitee_role', 'conference', 'date_joined')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'conference__name')

    fieldsets = (
        ("Informations générales", {
            'fields': ('user', 'conference', 'commitee_role')
        }),
        ("Détails temporels", {
            'fields': ('date_joined', 'created_at', 'updated_at')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20
