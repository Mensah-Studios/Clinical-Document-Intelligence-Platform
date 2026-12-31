from pathlib import Path

from dotenv import load_dotenv

env_file = Path(__file__).resolve().parent.parent.parent / '.env.dev'
load_dotenv(env_file)

from .base import *
