
from aiohttp import web
def setup_server(bot_dispatch_foo, dispatch_foo_name):
    app = web.Application()
    async def handle(request):
        bot_dispatch_foo(dispatch_foo_name)
        return web.Response(status=200)
    app.add_routes([web.post('/trigger', handle)])
    runner = web.AppRunner(app)
    return runner
async def start_server(runner, host, port):
    await runner.setup()
    site = web.TCPSite(runner, host, port)
    await site.start()