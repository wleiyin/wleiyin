from multiprocessing import util
from turtle import title
from urllib import request
from django.shortcuts import render
import markdown
from pathlib import Path


# Create your views here.

def index(request):
    return render(request, "main/index.html")
def posts(request):
   posts_path = Path("entries")
   entries = [p.stem for p in posts_path.glob("*.md")]
   return render(request, "main/posts.html", {"entries": entries})
def entry(request, title):
   post_path = Path("entries") / f"{title}.md"
   if not post_path.exists():
       post_path = Path("projects") / f"{title}.md"
   if post_path.exists():
       with open(post_path, "r") as f:
           content = f.read()
       html_content = markdown.markdown(content)
       return render(request, "main/entry.html", {"title": title, "content": html_content})
   else:
       return render(request, "main/entry.html", {"title": title, "content": "Post/Project not found."})
def projects(request):
    projects_path = Path("projects")
    entries = [p.stem for p in projects_path.glob("*.md")]
    return render(request, "main/projects.html", {"entries": entries})