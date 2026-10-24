# Setup
    pip install -r requirements.txt
    export GEMINI_API_KEY=...
    # optional: export GEMINI_MODEL=gemini-2.5-flash
    uvicorn main:app --reload

# Test
    curl -X POST localhost:8000/extract \
      -F files=@front.jpg -F files=@back.jpg -F files=@side.jpg
