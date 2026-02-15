from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from .models import toDoList, Item
from .forms import CreateNewList
# Create your views here.


def index(response,id):
    ls = toDoList.objects.get(id=id)
    
    if response.method =="POST":
        print(response.POST)
        if response.POST.get("save"):
            checked_items = response.POST.getlist("c") 
            for item in ls.item_set.all():
                if str(item.id) in checked_items:
                    item.complete=True
                else:
                    item.complete=False
                item.save()

        elif response.POST.get("newItem"):
            txt=response.POST.get("new")
            if len(txt)>2:
                ls.item_set.create(text=txt, complete=False)
            else:
                print("invalid")

    return render(response,"mainapp/list.html",{"ls":ls})

def home(request):
    return render(request, "mainapp/home.html")


@login_required
def create(request):
    if request.method == "POST":
        form = CreateNewList(request.POST)
        if form.is_valid():
            n = form.cleaned_data["name"]
            t = toDoList(listname=n, user=request.user)
            t.save()
            return HttpResponseRedirect(f"/todolist/{t.id}/")
    else:    
        form = CreateNewList()
    return render(request, "mainapp/create.html", {"form": form})




@login_required
def toDoListView(request):
    # Filter to-do lists by the logged-in user
    todolists = toDoList.objects.filter(user=request.user)
    return render(request, 'mainapp/todolist_view.html', {'todolists': todolists})

@login_required
def toDoListDetailView(request, id):
    todolist = get_object_or_404(toDoList, id=id, user=request.user)
    items = Item.objects.filter(todolist=todolist)

    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Item.objects.create(todolist=todolist, text=text, complete=False)
            return redirect('todolist-detail', id=id)

    return render(request, 'mainapp/todolist_detail.html', {'todolist': todolist, 'items': items})

@login_required
def todolist_detail(request, list_id):
    todolist = toDoList.objects.get(id=list_id)
    items = todolist.item_set.all()

    if request.method == 'POST':
        print(request.POST)
        if "save" in request.POST:
            checked_items = request.POST.getlist("c") 
            for item in items:
                if str(item.id) in checked_items:
                    item.complete = True
                else:
                    item.complete = False
                item.save()
        elif 'newItem' in request.POST:
            new_item_text = request.POST.get('text', '').strip()
            if new_item_text:
                Item.objects.create(todolist=todolist, text=new_item_text, complete=False)

    return render(request, 'mainapp/todolist_detail.html', {'todolist': todolist, 'items': items})