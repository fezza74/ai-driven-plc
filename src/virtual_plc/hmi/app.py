from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from virtual_plc.runtime import VirtualPLC
from pathlib import Path

# Base directory for static and template files
BASE_DIR = Path(__file__).resolve().parent

# FastAPI + PLC Initialization
app = FastAPI()

plc = VirtualPLC(logic_file="examples/simple_logic.st")

app.mount("/static", StaticFiles(directory="src/virtual_plc/hmi/static"), name="static")
templates = Jinja2Templates(directory="src/virtual_plc/hmi/templates")

# HMI API Endpoints
@app.post("/api/coil/{index}/{value}")
async def write_coil(index: int, value: int):
    plc.set_coil(index, bool(value))
    return {"status": "success", "index": index, "value": value}

@app.post("/api/register/{index}/{value}")
async def write_register(index: int, value: float):
    plc.set_register(index, value)
    return {"status": "success", "index": index, "value": value}

@app.get("/api/state")
async def get_state():
    return {"coils": plc.get_coils(), "registers": plc.get_registers()}

# HMI Web Interface
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(name="index.html", context={"request": request}, request=request)

# script enry point
def main():
    import uvicorn
    uvicorn.run("virtual_plc.hmi.app:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()