from typing import Optional

from django.core.cache import cache

from apps.auths.models import CustomUser


class PreferredLanguageCacheAccessor:
    """Gets, sets and deletes the preferred language of a user in the cache."""

    KEY_PREFIX = "preferred_language"
    TIMEOUT = 60 * 60 * 24  # 24 hours

    @classmethod
    def make_key(cls, user_id: int | str) -> str:
        """preferred_language:<user_id>"""
        return f"{cls.KEY_PREFIX}:{user_id}"

    @classmethod
    def get(cls, user_id: int | str) -> Optional[str]:
        """Returns the language from the cache. If it isn't there, from the database."""
        key: str = cls.make_key(user_id)
        language: Optional[str] = cache.get(key)

        if language is None:
            language = (
                CustomUser.objects.filter(id=user_id)
                .values_list("preferred_language", flat=True)
                .first()
            )
            if language is not None:
                cls.set(user_id, language)

        return language

    @classmethod
    def set(cls, user_id: int | str, language: str) -> None:
        cache.set(cls.make_key(user_id), language, timeout=cls.TIMEOUT)

    @classmethod
    def delete(cls, user_id: int | str) -> None:
        cache.delete(cls.make_key(user_id))
