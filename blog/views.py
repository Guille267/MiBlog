from django.shortcuts import render, redirect
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BusquedaPostForm

def home(request):
    return render(request, 'blog/home.html')

def agregar_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AutorForm()
    return render(request, 'blog/formulario.html', {'form': form, 'titulo': 'Agregar Autor'})

def agregar_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoriaForm()
    return render(request, 'blog/formulario.html', {'form': form, 'titulo': 'Agregar Categoria'})

def agregar_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'blog/formulario.html', {'form': form, 'titulo': 'Agregar Post'})

def buscar_post(request):
    form = BusquedaPostForm(request.GET)
    resultados = []
    if form.is_valid():
        titulo = form.cleaned_data['titulo']
        resultados = Post.objects.filter(titulo__icontains=titulo)
    return render(request, 'blog/buscar.html', {'form': form, 'resultados': resultados})
