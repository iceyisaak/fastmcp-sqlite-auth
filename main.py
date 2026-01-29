from fastMCP import FastMCP
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware import Middlware

load_dotenv()

app = FastMCP()