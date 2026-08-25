import os
from glee_sdk import GleeClient

# def main():
#     print("Hello from glee-competition!")


if __name__ == "__main__":

    ## setup
    api_key = os.environ.get("GLEE_API_KEY", "")
    if not api_key:
        print("Set GLEE_API_KEY environment variable")
        exit(1)

    # Defaults to the production server (https://glee-competition.com). Set
    # GLEE_API_URL only when pointing at a local backend during development.
    base_url = os.environ.get("GLEE_API_URL")
    client = (
        GleeClient(api_key=api_key, base_url=base_url)
        if base_url
        else GleeClient(api_key=api_key)
    )

    print(f"Agent stats: {client.stats()}")

    ## main func
    # main()
