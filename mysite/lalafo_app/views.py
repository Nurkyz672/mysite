from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from .models import Category, Product
from django.views.generic import DetailView
from .forms import ProductForm
from django.views.generic import UpdateView
from django.views.generic import DeleteView


def category_list(request):
    categories = Category.objects.all().order_by('id')
    return render(request, 'category_list.html', {'categories': categories})


def product_list(request):
    products = Product.objects.all().order_by('id')
    return render(request, 'product_list.html', {'products': products})


def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product_create.html', {'form': form})


class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'



class ProductUpdateView(UpdateView):
    queryset = Product.objects.all()
    form_class = ProductForm
    template_name = 'product_update.html'
    success_url = reverse_lazy('product_list')



class ProductDeleteView(DeleteView):
    queryset = Product.objects.all()
    template_name = 'product_delete.html'
    success_url = reverse_lazy('product_list')