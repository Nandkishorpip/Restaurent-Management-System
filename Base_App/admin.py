from django.contrib import admin

from Restaurent_Project.Base_App.models import ItemList, AboutUs, Items, Feedback, BookTable

# Register your models here.
admin.site.register(ItemList)
admin.site.register(Items)
admin.site.register(AboutUs)
admin.site.register(Feedback)
admin.site.register(BookTable)


