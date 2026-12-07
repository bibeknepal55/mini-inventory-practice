from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Product, Category 
from .forms import ProductForm
from django.contrib.auth.decorators import permission_required

# Create your views here.
def home(request):
    return render(request, 'catalog/home.html')



def product_list(request):

    search_query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')

    products = (
        Product.objects
        .select_related('category')
        .prefetch_related('suppliers')
        .order_by('name')
    )

    # Search by product name or description
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Filter by category
    selected_category = (
        int(category_id) if category_id.isdigit() else None
    )

    if selected_category is not None:
        products = products.filter(category_id=selected_category)

    categories = Category.objects.order_by('name')

    return render(request, 'catalog/products.html', {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
    })

def product_detail(request, pk):
    product = get_object_or_404(
        Product.objects.select_related('category', 'details')
        .prefetch_related('suppliers'),
        pk=pk
    )

    return render(request, 'catalog/product_detail.html', {
        'product': product
    })

@permission_required('catalog.add_product', raise_exception=True)
def product_create(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            product = form.save()

            return redirect('product_detail', pk=product.pk)

    else:
        form = ProductForm()

    return render(request, 'catalog/product_form.html', {
        'form': form,
        'page_title': 'Add New Product',
        'button_text': 'Save Product',
    })

@permission_required('catalog.change_product', raise_exception=True)
def product_update(request, pk):

    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()

            return redirect('product_detail', pk=product.pk)

    else:
        form = ProductForm(instance=product)

    return render(request, 'catalog/product_form.html', {
        'form': form,
        'page_title': 'Update Product',
        'button_text': 'Save Changes',
    })

@permission_required('catalog.delete_product', raise_exception=True)
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'catalog/product_confirm_delete.html', {
        'product': product
    })