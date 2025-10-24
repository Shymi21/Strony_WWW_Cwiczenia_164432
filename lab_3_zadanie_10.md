1. Category.objects.all()

2. Category.objects.get(id=3)

3. Category.objects.filter(name__startswith='S')

4. unikalne_nazwy = Topic.objects.values_list('category__name', flat=True).distinct()
print(unikalne_nazwy)

5. Post.objects.order_by('-title').values_list('title', flat=True)

6. new_category = Category(name='Nowa Kategoria Testowa')
   new_category.save()
