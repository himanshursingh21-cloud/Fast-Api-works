from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# This is the magic line your file was missing!
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Updated mock data with author and date_posted matching Corey's templates
posts: list[dict] = [
    {
        "id": 1,
        "title": "First Post",
        "author": "Corey Schafer",
        "content": "This is the content of the first post.",
        "date_posted": "January 12, 2026",
        "published": True
    },
    {
        "id": 2,
        "title": "Second Post",
        "author": "Jane Doe",
        "content": "This is the content of the second post.",
        "date_posted": "January 13, 2026",
        "published": False
    }
]

@app.get("/", name="home")
async def home(request: Request):
    # Pass 'request' explicitly as the first argument, THEN your template name, THEN your context data dictionary
    return templates.TemplateResponse(request, "home.html", {"posts": posts})