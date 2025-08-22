from django.shortcuts import render, redirect, get_object_or_404
from .models import Filme
from .forms import FilmeForm

def lista_filmes(request):
    filmes = Filme.objects.all()
    return render(request, 'catalogo/lista_filmes.html', {'filmes': filmes})

def detalhe_filme(request, pk):
    filme = get_object_or_404(Filme, pk=pk)
    return render(request, 'catalogo/detalhe_filme.html', {'filme': filme})

def criar_filme(request):
    if request.method == 'POST':
        form = FilmeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_filmes')
    else:
        form = FilmeForm()
    return render(request, 'catalogo/form_filme.html', {'form': form})

def editar_filme(request, pk):
    filme = get_object_or_404(Filme, pk=pk)
    if request.method == 'POST':
        form = FilmeForm(request.POST, instance=filme)
        if form.is_valid():
            form.save()
            return redirect('detalhe_filme', pk=filme.pk)
    else:
        form = FilmeForm(instance=filme)
    return render(request, 'catalogo/form_filme.html', {'form': form})

def excluir_filme(request, pk):
    filme = get_object_or_404(Filme, pk=pk)
    if request.method == 'POST':
        filme.delete()
        return redirect('lista_filmes')
    return render(request, 'catalogo/confirma_exclusao.html', {'filme': filme})
