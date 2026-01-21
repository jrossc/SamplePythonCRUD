from fastapi import FastAPI
from controllers import itemcontroller, personcontroller   

app = FastAPI()
app.include_router(personcontroller.router)
app.include_router(itemcontroller.router)
