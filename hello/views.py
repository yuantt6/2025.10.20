from django.shortcuts import render
from django.http import HttpResponse


def hello_world(request):
    """Hello World视图函数"""
    return render(request, 'hello/hello.html', {
        'message': 'Hello, World!',
        'title': '欢迎页面'
    })


def simple_hello(request):
    """简单的Hello World响应"""
    return HttpResponse("<h1>Hello, World!</h1><p>这是一个简单的Hello World页面</p>")