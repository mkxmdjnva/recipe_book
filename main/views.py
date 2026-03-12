from .models import Recipe
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, logout, authenticate
import main.forms as forms
from .forms import RecipeForm

# Create your views here.
@login_required(login_url="/")
def home(request):
    return render(request, "index.html")

def register_view(request):
    if request.POST:
        form = forms.CustomUserForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Successfully saved" )
            return redirect("/")
        else:
            messages.error(request, f"Wrong: {form.errors}")
            return redirect("/register")
    form = forms.CustomUserForm()
    return render(request, "auth_form.html", {"form": form})

def home(request):
    search = request.GET.get("search")
    recipes = Recipe.objects.all()
    if search:
        recipes = recipes.filter(title__icontains=search)
    return render(request , "index.html", {"recipes": recipes})

def add_recipe(request):
    if request.POST:
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        Recipe.objects.create(title=title, description=description, image=image)
        return redirect("all_recipe")    
    return render(request, "admin recipe_create.html")

def all_recipe(request):
    all_recipe = Recipe.objects.all()
    search = request.GET.get('search')
    if search:
        recipes = Recipe.objects.filter(title__icontains=search)
    else:
        recipes = Recipe.objects.all()

    context ={
        'recipes': recipes,
        'all_recipes': all_recipe
    }

    return render(request, 'recipe_list.html', context)

def see_all(request):
    return render(request, "recipe_list.html")


def search_recipes(request):
    search = request.GET.get("search")
    recipe_list = Recipe.objects.all()
    if search:
        recipe_list = recipe_list.filter(title__icontains=search)
        
    context = {
        "recipes": recipe_list
    }
    return render(request, "index.html", context)

def login_view(request):
    if request.user.is_authenticated:
        return redirect("/home")
    if request.POST:
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Welcome!")
                return redirect("/home")
            else:
                messages.error(request, "Username or Password wrong")
                return redirect("/")
        else:
            messages.error(request, "Username or Password wrong")
            return redirect("/")
    form = AuthenticationForm()
    return render(request, "auth_form.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "Bye!")
    return redirect("/")


def update_recipe(request, recipe_id):
    instance=get_object_or_404(Recipe, pk=recipe_id)
    if request.method == "POST":
        form = forms.RecipeForm(request.POST , instance=instance)
        if form.is_valid():
            form.save()
            return redirect("/")
        else:
            return redirect(f"/recipe/update/{recipe_id}")
    form = forms.RecipeForm(instance=instance)
    context ={
        'form': form, 
        'recipe':instance,
    }
    form = forms.RecipeForm(instance=instance)
    return render(request, "edit_recipe.html", context)

def delete_recipe(request, pk):
    instance= Recipe.objects.get(pk=pk)
    instance.delete()
    return  redirect("/client/profile")

@login_required(login_url="/")
def recipe_detail(request, recipe_id):
    recipe_detail=Recipe.objects.filter(id=recipe_id).first()
    context = {
        'object': recipe_detail
    }
    return render(request, "recipe_detail.html", context)

@login_required(login_url="/")
def client_profile(request):
    recipes = Recipe.objects.all()
    return render(request, "client_profile.html", {"recipes": recipes})


def update_profile(request):
     return render

@login_required
def profile_view(request):
    user = request
    recipes = Recipe.objects.all()
    liked_recipes = Recipe.objects.filter(likes=user)
    comments_count = Recipe.objects.filter(author=user).count()
    context = {
        'user': user,
        "recipes": recipes,
        'liked_recipes': liked_recipes,
        'comments_count': comments_count,
    }
    
    return render(request, 'profile_update.html', context)

def logout_view(request):
    logout(request)
    messages.info(request, "Bye")
    return redirect('/')


def recipe_update(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('/client/profile')
    else:
        form = RecipeForm(instance=recipe)
    
    return render(request, 'edit_recipe.html', {'form': form, 'recipe': recipe})


def recipe_update(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('recipe_list.html') 
    else:
        form = RecipeForm(instance=recipe)
    
    return render(request, 'recipe_change.html', {'form': form, 'recipe': recipe})


def recipe_update(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    
    if request.method == "POST":
        # Request.FILES rasm yuklash uchun shart
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('/client/profile')
    else:
        form = RecipeForm(instance=recipe)
    
    return render(request, 'recipe_change.html', {'form': form, 'recipe': recipe})
