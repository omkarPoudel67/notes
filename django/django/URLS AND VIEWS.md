## Views
in django view is a python function or class that takes a web request and returns a web response
think of it as the brain of your site it shows, it decides :
- what data to show 
- what templayte to use 
- what response to give, HTML, JSON, text etc.
#### `from django.http import HttpResponse`
this means we are importing httpResponse from http module 
###### what is http response?

its a class that lets you return a response(usually html template or text)
eg:
`from django.http import HttpResponse`

`def my_view(request):` %% this is how you create a view function by adding request as parameter %%
    `return HttpResponse("Hello, world!")`%% this returns Httpresponst to the request%%
