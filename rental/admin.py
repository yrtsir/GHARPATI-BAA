from django.contrib import admin
from .models import Profile, Area, House, Favorite, RentalRequest, Booking, HouseImage, ContactMessage

admin.site.site_header = 'GHARPATTI BAA Administration'
admin.site.site_title = 'GHARPATTI BAA Admin'
admin.site.index_title = 'Site Management'


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone', 'address', 'created_at')
    list_filter = ('role', 'created_at')
    search_fields = ('user__username', 'user__email', 'phone', 'address')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Account', {'fields': ('user', 'role')}),
        ('Contact Details', {'fields': ('phone', 'address', 'profile_image')}),
        ('Metadata', {'fields': ('created_at',)}),
    )


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ('name', 'house_count')
    search_fields = ('name',)
    ordering = ('name',)

    @admin.display(description='Houses Listed')
    def house_count(self, obj):
        return obj.houses.count()


class HouseImageInline(admin.TabularInline):
    model = HouseImage
    extra = 1


@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'area', 'price', 'house_type', 'status', 'bedrooms', 'bathrooms', 'created_at')
    inlines = [HouseImageInline]
    list_filter = ('status', 'house_type', 'area', 'furnished', 'pet_friendly', 'parking')
    search_fields = ('title', 'address', 'description', 'owner__username')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('status',)
    fieldsets = (
        ('Basic Info', {'fields': ('owner', 'title', 'description', 'image')}),
        ('Location', {'fields': ('area', 'address')}),
        ('Pricing & Type', {'fields': ('price', 'house_type', 'status')}),
        ('Features', {'fields': ('bedrooms', 'bathrooms', 'parking', 'furnished', 'pet_friendly')}),
        ('Metadata', {'fields': ('created_at', 'updated_at')}),
    )


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'house', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'house__title')
    ordering = ('-created_at',)


@admin.register(RentalRequest)
class RentalRequestAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'house', 'status', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at')
    search_fields = ('tenant__username', 'house__title', 'message')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('status',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'house', 'start_date', 'end_date', 'active', 'created_at')
    list_filter = ('active', 'start_date')
    search_fields = ('tenant__username', 'house__title')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)


@admin.register(HouseImage)
class HouseImageAdmin(admin.ModelAdmin):
    list_display = ('house', 'created_at')
    search_fields = ('house__title',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)