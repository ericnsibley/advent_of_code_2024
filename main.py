from fastapi import FastAPI, Request, UploadFile, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
from aoc import run, available_days, parts_for_day

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    days = available_days()
    return templates.TemplateResponse("index.html", {"request": request, "days": days})

@app.get("/day/{day}", response_class=HTMLResponse)
async def day_page(request: Request, day: int):
    parts = parts_for_day(day)
    return templates.TemplateResponse("day.html", {"request": request, "day": day, "parts": sorted(parts)})

@app.post("/day/{day}/solve", response_class=HTMLResponse)
async def solve(
    request: Request,
    day: int,
    part: int = Form(...),
    input_text: str = Form(""),
    input_file: UploadFile | None = None,
):
    if input_file and not input_text:
        input_text = (await input_file.read()).decode()
    output = run(day, part, input_text or "")
    return templates.TemplateResponse("_result.html", {"request": request, "day": day, "part": part, "output": output})
