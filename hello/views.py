from django.shortcuts import render
from django.http import HttpResponse


def hello_world(request):
    """Hello World视图函数"""
    return render(request, 'hello/hello.html', {
        'message': '20231201083 张黔芬',
        'title': '个人信息页面'
    })


def simple_hello(request):
    """简单的个人信息响应"""
    return HttpResponse("<h1>20231201083 张黔芬</h1><p>这是一个简单的个人信息页面</p>")


def single_page(request):
    """单页分页视图函数"""
    return render(request, 'singlepage.html')