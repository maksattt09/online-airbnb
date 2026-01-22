from modeltranslation.translator import TranslationOptions, register
from .models import UserProfile, City, Rules, Guest, Property, Review

@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('role',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Rules)
class RulesTranslationOptions(TranslationOptions):
    fields = ('rules',)

@register(Guest)
class GuestTranslationOptions(TranslationOptions):
    fields = ('guest_name',)

@register(Review)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('comment',)


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'address', 'property_type',)
