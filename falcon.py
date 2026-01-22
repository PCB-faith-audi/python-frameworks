import falcon

class HelloWorldResource:
    def on_get(self, req, resp):
        resp.status = falcon.HTTP_200
        resp.text = 'Hello, Falcon World!'

app = falcon.App()
app.add_route('/hello', HelloWorldResource())