from django.contrib import admin

from .models import Person, Event, Concept, Organization, Material, M_to_Person, M_to_Organization

admin.site.register(Person)
admin.site.register(Event)
admin.site.register(Concept)
admin.site.register(Organization)
admin.site.register(Material)
admin.site.register(M_to_Person)
admin.site.register(M_to_Organization)

