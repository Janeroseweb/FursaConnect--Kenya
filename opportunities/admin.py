from django.contrib import admin
from .models import Opportunity, UserProfile


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'organization',
        'category',
        'location',
        'deadline',
        'is_verified'
    )
    list_filter = ('category', 'is_verified')
    search_fields = ('title', 'organization', 'location')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'account_type', 'full_name', 'university')
    list_filter = ('account_type',)
    search_fields = ('user__username', 'full_name', 'university')