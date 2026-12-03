# 🚀Backend that uses gemini-3.5-flash-lite to recognise image and explain it
## 🧑‍🎓For educational purposes and created as an exercise
Basic backend Python FastAPI task that uses gemini model 3.5-flash-lite to recognise images and describes the details.


## Project tree
```
app
├── __init__.py
├── __pycache__
│   ├── __init__.cpython-315.pyc
│   └── main.cpython-315.pyc
├── main.py
├── routers
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-315.pyc
│   │   └── gemini_image.cpython-315.pyc
│   └── gemini_image.py
└── script
    ├── Batko-1.jpg
    ├── __init__.py
    └── script.py

```
There are given exampe. They are not included in the repo.

## How to start the project(for macOS/Linux)
```
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
```
### To start the server
```
    fastapi dev app/main.py
```
