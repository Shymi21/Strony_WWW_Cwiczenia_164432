from django.contrib import admin
from .models import Category, Topic, Post


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    list_display_links = ('id', 'name',)
    list_filter = ('name',)


class TopicAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    list_display_links = ('id', 'name',)
    list_filter = ('name',)


class PostAdmin(admin.ModelAdmin):

    def topic_with_category(self, obj):
        topic_name = obj.topic.name
        category_name = obj.topic.category.name

        return f'{topic_name} ({category_name})'

    topic_with_category.short_description = 'Topic'

    def short_text_display(self, obj):
        words = obj.text.split()[:5]
        short_text = " ".join(words)

        if len(obj.text.split()) > 5:
            return f"{short_text}..."

        return short_text

    short_text_display.short_description = 'Tekst (Skrócony)'

    list_filter = (
        'topic',
        'created_by',
        'topic__category',
    )

    list_display = (
        'title',
        'topic_with_category',
        'created_by',
        'short_text_display',
        'created_at',
        'updated_at'
    )

    readonly_fields = ('created_at',)


admin.site.register(Category, CategoryAdmin)
admin.site.register(Topic, TopicAdmin)
admin.site.register(Post, PostAdmin)