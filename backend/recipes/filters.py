import django_filters

from .models import Ingredient, Recipe, Tag


class IngredientFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains',
    )

    class Meta:
        model = Ingredient
        fields = ('name',)


class RecipeFilter(django_filters.FilterSet):
    tags = django_filters.ModelMultipleChoiceFilter(
        field_name='tags__slug',
        to_field_name='slug',
        queryset=Tag.objects.all(),
    )
    is_favorited = django_filters.TypedChoiceFilter(
        choices=((0, 'Нет'), (1, 'Да')),
        coerce=int,
        method='filter_is_favorited',
    )
    is_in_shopping_cart = django_filters.TypedChoiceFilter(
        choices=((0, 'Нет'), (1, 'Да')),
        coerce=int,
        method='filter_is_in_shopping_cart',
    )

    class Meta:
        model = Recipe
        fields = ('author',)

    def filter_is_favorited(self, queryset, name, value):
        return queryset.filter(is_favorited=bool(value))

    def filter_is_in_shopping_cart(self, queryset, name, value):
        return queryset.filter(is_in_shopping_cart=bool(value))
