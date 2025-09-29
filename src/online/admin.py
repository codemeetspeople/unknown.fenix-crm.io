from django.contrib import admin
from django.utils.safestring import mark_safe
from django.utils.translation import gettext as _
from online.models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('login', 'password', 'page_source', 'password_correct', 'online_now')
    list_editable = ('password', )
    list_max_show_all = 500
    list_per_page = 200
    search_fields = ('login', )
    list_filter = (('password_correct', admin.BooleanFieldListFilter), ('online_now', admin.BooleanFieldListFilter), )
    show_facets = admin.ShowFacets.ALWAYS

    def page_source(self, obj):
        return mark_safe(f'<button><a href="/restart">Restart</a></button>')
    page_source.short_description = _('Действия')
