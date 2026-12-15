from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from.models import *

# Create your views here.

def home(request):
    return render(request, 'home.html')


def function1(request):
    return HttpResponse("Wlcome to django project")

def display_login1(request):
    return render(request,'login1.html')

def display_register1(request):
    return render(request,'register1.html')

def registeration(request): 
    if request.method =='POST':
        username = request.POST['username']
        Email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        check = register_tb.objects.filter(Email=Email)
        if check:
            return render(request,'register1.html',{'msg':'Already exist'})
        else:    
            my_user = register_tb()
            my_user.username = username
            my_user.Email =Email
            my_user.password = password
            my_user.cnfrm_password= confirm_password
            my_user.save()
            return HttpResponseRedirect('/')
    else:
        return HttpResponseRedirect('/display_register1/')


def display_recipebook(request):    
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            recipe = recipe_tb.objects.all()
            return render(request,'recipe book.html',{'my_recipes':recipe})
    except KeyError:
        pass 
    return HttpResponseRedirect('/')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = register_tb.objects.filter(username = username,password = password)
        if user:
            my_user = user[0]
            request.session['user_id']= my_user.id
            uid = request.session['user_id']
            return HttpResponseRedirect('/display_recipebook/')
        else:
            return HttpResponseRedirect('/')
    else:
        return render(request, 'login1.html')
def display_add_recipe(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            return render(request,'add recipe.html')
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def display_recipe_table(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            uid = request.session['user_id']
            my_recipe = recipe_tb.objects.filter(user_id=uid)
            return render(request,'recipe table.html',{'recipe':my_recipe})
    except KeyError:
       pass 
    return HttpResponseRedirect('/')
def add_recipe(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            if request.method=='POST':
                uid =request.session['user_id']
                user_id = register_tb.objects.get(id=uid)
                recipe_name =request.POST['recipeName']
                recipe_image = request.FILES['recipeImage']
                ingredients = request.POST['ingredients']
                description = request.POST['description']
                

                my_recipe = recipe_tb()
                my_recipe.Recipe_Name = recipe_name
                my_recipe.Image = recipe_image
                my_recipe.ingredients = ingredients
                my_recipe.description = description
                my_recipe.user_id = user_id
                my_recipe.save()
                return HttpResponseRedirect('/display_recipe_table/')
            else:
                return HttpResponseRedirect('/display_add_recipe/')
                
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def edit_recipe(request):
    try:
        request.session['user_id']
    
        if 'user_id' in request.session:
            rid = request.GET.get('id')
            uid = request.session['user_id']
            recipe = recipe_tb.objects.filter(id=rid, user_id=uid)
            return render(request,'edit recipe.html',{'my_recipe':recipe})
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def edit_recipe2(request):
    try:
        if 'user_id' in request.session:

            rid = request.POST['recipe_id']
            uid = request.session['user_id']

            recipe_name = request.POST['recipeName']
            ingredients = request.POST['ingredients']
            description = request.POST['description']

            recipe = recipe_tb.objects.filter(
                id=rid, user_id=uid
            ).first()

            if recipe:
                recipe.Recipe_Name = recipe_name
                recipe.ingredients = ingredients
                recipe.description = description

                image = request.FILES.get('recipeImage')

                if image:
                    recipe.Image = image

                recipe.save()

                return HttpResponseRedirect("/display_recipe_table/")

        return HttpResponseRedirect('/')

    except KeyError:
        return HttpResponseRedirect('/')
def delete_recipe(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:

            rid = request.GET.get('id')
            uid = request.session['user_id']
            recipe = recipe_tb.objects.filter(id=rid, user_id=uid).delete()
            return HttpResponseRedirect("/display_recipe_table/")
        else:
             return HttpResponseRedirect("/display_recipe_table/")
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def update_profile(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            uid = request.session['user_id']
            user = register_tb.objects.filter(id = uid)
            return render(request,'update profile.html',{'my_user':user})
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def update(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            uid = request.session['user_id']
            user_name = request.POST['username']
            email = request.POST['email']
            user= register_tb.objects.filter(id=uid).update(username=user_name,Email=email)

            return HttpResponseRedirect('/update_profile/')
        else:
            return HttpResponseRedirect('/update_profile/')
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def single_name(request):
    try:
        request.session['user_id']
        if 'user_id' in request.session:
            rid = request.GET.get('id')
            recipe = recipe_tb.objects.filter(id=rid)
            return render(request,'recipe name.html',{'my_recipe':recipe})
    except KeyError:
        pass 
    return HttpResponseRedirect('/')

def logout(request):
    if request.session.has_key('user_id'):
      del request.session['user_id']
      return HttpResponseRedirect('/')
    else:
        return HttpResponseRedirect('/display_recipebook/')


















            






