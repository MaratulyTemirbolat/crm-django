from django.contrib.admin import register, ModelAdmin, action
from django.core.handlers.wsgi import WSGIRequest
from django.db.models import QuerySet
from django.utils.html import format_html
from django.utils.translation import gettext, gettext_lazy, ngettext

from apps.auths.models import CustomUser


@register(CustomUser)
class CustomUserAdmin(ModelAdmin):
    """CustomUser model admin configuration class."""

    list_display = (
        "id",
        "email",
        "full_name",
        "is_active",
        "is_deleted",
    )
    list_filter = (
        "is_staff",
        "is_active",
    )
    # fields = (
    #     "id",
    #     "email",
    # )
    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
        "deleted_at",
    )
    search_fields = (
        "id",
        "email",
    )
    filter_horizontal = (
        "user_permissions",
    )
    # list_editable = (
    #     "full_name",
    # )
    fieldsets = (
        (
            gettext_lazy("General information"),
            {
                'fields': (
                    "id",
                    "email",
                    "full_name",
                    "preferred_language",
                )
            },
        ),
        (
            gettext_lazy("Permissions"),
            {
                'fields': (
                    ("is_staff", "is_active"),
                    "user_permissions",
                )
            },
        ),
        (
            gettext_lazy("Date and time information"),
            {
                'fields': (
                    "created_at",
                    "updated_at",
                    "deleted_at",
                )
            },
        ),
    )
    list_per_page = 50
    actions = ("deactivate_users",)
    list_display_links = (
        "id",
        "email",
    )

    def get_readonly_fields(self, request: WSGIRequest, obj: CustomUser | None = None) -> tuple[str, ...]:
        if obj:
            return (
                "full_name",
                "email",
                "password",
            ) + self.readonly_fields
        return self.readonly_fields


    def is_deleted(self, instance: CustomUser) -> str:
        """Return html wrapped information about user existence."""

        if instance.deleted_at:
            return format_html('<span style="color: red;">{}</span>', gettext("Deleted"))
        return format_html('<span style="color: green;">{}</span>', gettext("Not deleted"))
    is_deleted.short_description = gettext_lazy("Status")

    @action(description=gettext_lazy("Deactivate selected users"), permissions=("change",))
    def deactivate_users(self, request: WSGIRequest, queryset: QuerySet[CustomUser]) -> None:
        """Turns off the selected users."""

        count: int = queryset.exclude(id=request.user.id).update(is_active=False)
        self.message_user(
            request,
            ngettext(
                "%(count)d user was deactivated.",
                "%(count)d users were deactivated.",
                count,
            ) % {"count": count},
        )

    # def get_fields(self, request: WSGIRequest, obj: CustomUser | None = None) -> tuple[str, ...]:
    #     current_user: CustomUser | None = request.user
    #     if isinstance(current_user, CustomUser) and "t.maratuly" in current_user.email:
    #         return (
    #             "id",
    #         )
    #     return (
    #         "id",
    #         "email",
    #         ("full_name", "password",),
    #     )
