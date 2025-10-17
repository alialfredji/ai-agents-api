
from src.fastapi.client import FastApiClient, FastApiConfig
from src.fastapi.example_route import router as example_router

fast_api_config = FastApiConfig(
    title="AI Agents API",
    debug=True,
    host="0.0.0.0",
    port=8080,
)

fast_api_client = FastApiClient(fast_api_config)

def main():
    # Add routes here...
    fast_api_client.add_route(example_router)

    # Run the api
    fast_api_client.run()

if __name__ == "__main__":
    main()
