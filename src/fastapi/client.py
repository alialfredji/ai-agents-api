import uvicorn
from fastapi import FastAPI


class FastApiConfig:
    def __init__(
        self,
        title="FastAPI App",
        debug=False,
        version="2.0",
        openapi_url="/openapi.json",
        docs_url="/docs",
        redoc_url="/redoc",
        root_path="",
        host="0.0.0.0",
        port=8080,
    ):
        self.title = title
        self.debug = debug
        self.version = version
        self.openapi_url = openapi_url
        self.docs_url = docs_url
        self.redoc_url = redoc_url
        self.root_path = root_path
        self.host = host
        self.port = port


class FastApiClient:
    def __init__(self, config: FastApiConfig):
        self.config = config
        self.app = FastAPI(
            title=config.title,
            debug=config.debug,
            version=config.version,
            openapi_url=config.openapi_url,
            docs_url=config.docs_url,
            root_path=config.root_path,
        )

        self.init()

    def init(self):
        self.app.get("/")(lambda: {"message": "check docs at /docs or /redoc"})

    def add_route(self, router):
        self.app.include_router(router)

    def run(self):
        uvicorn.run(self.app, host=self.config.host, port=self.config.port)
