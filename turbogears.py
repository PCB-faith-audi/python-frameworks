from wsgiref.simple_server import make_server
from tg import MinimalApplicationConfigurator, expose, TGController

class RootController(TGController):
    @expose(content_type='text/plain')
    def index(self):
        return "Hello, TurboGears World!"
    
config = MinimalApplicationConfigurator()
config.update_blueprint({'root_controller': RootController()})

httpd = make_server('', 8080, config.make_wsgi_app())
httpd.serve_forever()