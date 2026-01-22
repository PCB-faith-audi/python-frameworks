from sanic import Sanic
from sanic.response import text

app = Sanic("HelloSanicApp")

@app.get("/")
async def hello_world(request):
    return text("Hello, Sanic World!")

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000)