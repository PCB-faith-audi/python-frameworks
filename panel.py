import panel as pn

def say_hello(name):
    return f"Hello, {name}!"

pn.extension()
pn.interact(say_hello, name='World').servable()