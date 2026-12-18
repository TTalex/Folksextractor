# Product extraction proof of concept

See [testdata/notes.md](testdata/notes.md) for results.

Besides the notes document, this projet is not documented, please ignore the work in progress files.

# Technical notes

## Setup
    pip install -r requirements.txt
    export GEMINI_API_KEY=...
    # optional: export GEMINI_MODEL=gemini-2.5-flash
    uvicorn main:app --reload

## Test
    curl -X POST localhost:8000/extract \
      -F files=@front.jpg -F files=@back.jpg -F files=@side.jpg
