from fastapi import FastAPI
import socket

app = FastAPI()

@app.get("/mult")
def multplica(op1: float, op2: float):
    resultado = op1 * op2
    container_id = socket.gethostname()

    return {
        "operacao": "multiplicacao",
        "op1": op1,
        "op2": op2,
        "resultado": resultado,
        "container_atendente": container_id
    }
    