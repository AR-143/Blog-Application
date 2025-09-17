from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,authenticate
from django.shortcuts import render,redirect,get_object_or_404
from .models import Post
from .forms import PostForm, CreateUserForm
from django.contrib import messages

# Create your views here.
def register(request):
     form = CreateUserForm()
     if request.method == "POST":
          form = CreateUserForm(request.POST)
          if form.is_valid():
               form.save()
               user = form.cleaned_data.get("username")
               messages.success(request,"Account created for " + user )
               return redirect("login")
     return render(request, "register.html",{'form':form})

def loginView(request):
        if request.method == "POST":
          username =  request.POST.get("username")
          password =  request.POST.get("password")
          
          user = authenticate(request, username=username, password=password)
          if user is not None:
               login(request, user)
               return redirect("home")

        return render(request, "login.html")

def home(request):
    posts = Post.objects.all().order_by("-created_at")
    return render(request, "home.html", {'posts':posts})

def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
            form = PostForm()
    return render(request, "post_form.html", {'form':form})


def update_post(request, pk):
     post = get_object_or_404(Post, pk=pk)
     if request.method == "POST":
          form = PostForm(request.POST, instance=post)
          if form.is_valid():
               form.save()
               return redirect("home")
     else:
        form = PostForm(instance=post)
     return render(request, "post_form.html", {'form':form})


def delete_post(request, pk):
     post = get_object_or_404(Post, pk=pk)
     post.delete()
     return redirect("home")