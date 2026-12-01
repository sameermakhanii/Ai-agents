# # # import libs / pkgs
# # from fastapi import FastAPI
# # from dotenv import load_dotenv

# # # import database
# # from core.database.postgres import engine

# # # import routes
# # from modules.ai_team.router import ai_agent_router

# # # middlewares
# # from middlewares.authenticate import api_authenticate_key

# # # load DB
# # load_dotenv()
# # engine()


# # app = FastAPI()
# # app.middleware("http")(api_authenticate_key)

# # app.include_router(ai_agent_router, tags=["Dev Team"])

# # Load environment variables first
# from dotenv import load_dotenv

# load_dotenv()

# # Import libraries
# from fastapi import FastAPI

# # Import database
# from core.database.postgres import engine

# # Import routes
# from modules.ai_team.router import ai_agent_router

# # Import middleware
# from middlewares.authenticate import api_authenticate_key

# # Load database
# engine()

# app = FastAPI()

# # Register middleware
# app.middleware("http")(api_authenticate_key)

# # Register routes
# app.include_router(ai_agent_router, tags=["Dev Team"])

# Load environment variables first
from dotenv import load_dotenv

load_dotenv()

# Import libraries
from fastapi import FastAPI

# Import database
from core.database.postgres import engine

# Import routes
from modules.ai_team.router import ai_agent_router

# Import middleware
from middlewares.authenticate import api_authenticate_key

# Load database
engine()

app = FastAPI()

# Register middleware
app.middleware("http")(api_authenticate_key)

# Register routes
app.include_router(ai_agent_router, tags=["Dev Team"])