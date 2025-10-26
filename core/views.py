from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import Animal, Consulta, Client
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import ConsultaForm, AnimalForm, ClienteForm

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm
        return render(request, 'login.html', {'form':form})



@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('home')


@login_required(login_url='login')
def list_animals(request):
    animals = Animal.objects.all()
    return render(request, 'list_animals.html', {'animals': animals})



@login_required(login_url='login')
def agendar_consulta(request):
    cliente = None 
    animais = None

    if request.method == 'POST':
        #botão buscar cliente
        if 'buscar' in request.POST:
            cpf = request.POST.get('cpf')
            try:
                cliente = Client.objects.get(cpf=cpf)
                animais = cliente.animais.all()
                form = ConsultaForm()
            except Client.DoesNotExist:
                messages.error(request, "Cliente não encontrado")
                form = ConsultaForm()

        #botão salvar consulta
        elif 'salvar' in request.POST:
            form = ConsultaForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,'Consulta agendada com sucesso')
                return redirect('consultas')
            else:
                messages.error(request, e.message)
    else:
        form = ConsultaForm()
    
    form_pet = AnimalForm()
    form_cliente = ClienteForm()
    return render(request, 'agendar_consulta.html', {'form': form,'cliente': cliente,
        'animais': animais,
        'form_pet':form_pet,
        'form_cliente' : form_cliente})


@login_required(login_url='login')
def lista_clientes(request):
    clientes = Client.objects.all().order_by('-id')
    return render(request, 'lista_clientes.html', {'clientes': clientes})


@login_required(login_url='login')
def add_cliente(request):
    if request.method == 'POST':
        form_cliente = ClienteForm(request.POST)
        if form_cliente.is_valid():
            cliente = form_cliente.save()
            return JsonResponse(
                {'redirect_url': f'/agendar_consulta?cpf={cliente.cpf}'}) 
        else:
            return JsonResponse({'errors': form.errors}, status=400)
    else:
        form_cliente = ClienteForm()
        return render(request, 'add_liente_modal.html', {'form_cliente': form_cliente})



@login_required(login_url='login')
def add_animal(request):
    if request.method == 'POST':
        form = AnimalForm(request.POST)
        if form.is_valid():
            animal = form.save(commit=False) 
            cpf = request.POST.get("cpf")
            # print(cpf)
            animal.dono = Client.objects.get(cpf=cpf) 
            animal.save()
            return JsonResponse({
                'id': animal.id, 
                'nome': animal.nome, 
                'raca': animal.raca
                })
        else:
            return JsonResponse({'errors': form.errors}, status=400)
    else:
        form = AnimalForm()
    return render(request, 'animal/add_animal_modal.html', {'form': form})



@login_required(login_url='login')
def lista_consultas(request):
    consultas = Consulta.objects.all().order_by('data')
    return render(request, 'lista_consultas.html', {'consultas':consultas})




@login_required(login_url='login')
def consulta_eventos(request):
    eventos = []
    for c in Consulta.objects.all():
        eventos.append({
            "id": c.id,
            "title": f"{c.animal.nome} - {c.veterinario.nome}",
            "start": c.data.strftime("%Y-%m-%dT%H:%M:%S"),
        })
    #print(eventos)
    return JsonResponse(eventos, safe=False)



def consulta_eventos_veterinario(request):
    veterinario_id = request.GET.get("veterinario")

    if not veterinario_id:
        return JsonResponse([], safe=False)

    consultas = (
        Consulta.objects.filter(veterinario_id=veterinario_id)
        .select_related("animal", "veterinario")
    )

    consultas_dict = {
        c.data.strftime("%Y-%m-%dT%H"): c.id for c in consultas
    }

    eventos = [
        {
            "id": c.id,
            "title": f"{c.animal.nome} - {c.veterinario.nome}",
            "start": c.data.strftime("%Y-%m-%dT%H:%M:%S"),
            "color": "#dc3545", #vermelho
        }
        for c in consultas
    ]


    print(veterinario)
    eventos = []
    for c in Consultas.objects.filter(veterinario__id=veterinario):
        eventos.append({
            "id": c.id,
            "title": f"{c.animal.nome} - {c.veterinario.nome}",
            "start": c.data.strftime("%Y-%m-%dT%H:%M:%S"),
            "color": "green"
        })