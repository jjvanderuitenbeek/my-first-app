#uvicorn src.back-end.api-main:app --reload --port 8000
#http://127.0.0.1:8000/square/5

from fastapi import FastAPI
import asyncio

app = FastAPI()

# Simple coroutine to simulate background work
#async def compute_square(n: int) -> int:
#    await asyncio.sleep(5)  # simulate delay
#    return n * n

def compute_square(n: int) -> int:
    return n * n


# square function is decorated by fastapi get functie, ofwel de square functie wordt in de get() functie gewrapped
# ofwel: als iemand de fastapi get functie aanroept, wordt de functie square gepakt door de decorator
@app.get("/square/{number}")
def square(number: int):
    result = compute_square(number)
    return {"number": number, "square": result}
