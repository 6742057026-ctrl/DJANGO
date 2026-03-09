from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .models import Member


def members(request):
    mymembers = Member.objects.all()
    return render(request, 'members/all_members.html', {
        'mymembers': mymembers
    })


def add(request):
    return render(request, 'members/add.html')


def addrecord(request):
    first = request.POST['first']
    last = request.POST['last']

    member = Member(firstname=first, lastname=last)
    member.save()

    return HttpResponseRedirect('/members/')


def update(request, id):
    mymember = Member.objects.get(id=id)
    return render(request, 'members/update.html', {
        'mymember': mymember
    })


def updaterecord(request, id):
    firstname = request.POST['firstname']
    lastname = request.POST['lastname']

    member = Member.objects.get(id=id)
    member.firstname = firstname
    member.lastname = lastname
    member.save()

    return redirect('members')


def delete(request, id):
    member = Member.objects.get(id=id)
    member.delete()
    return redirect('members')


def details(request, id):
    mymember = Member.objects.get(id=id)
    return render(request, 'members/details.html', {
        'mymember': mymember
    })