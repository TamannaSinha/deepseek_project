\# DeepSeek — Meme Sentiment (prototype)



Minimal project skeleton: FastAPI backend (server/) and static client (client/).



\## Run backend

(inside server/)

1\. python -m venv venv

2\. venv\\Scripts\\activate

3\. pip install -r requirements.txt

4\. python -m textblob.download\_corpora

5\. uvicorn app:app --reload --port 8000



\## Run client

1\. from project root: cd client

2\. python -m http.server 5500

3\. Open http://localhost:5500 in your browser



\## Git

This repo is initialized locally. Create a GitHub repo and push (see instructions).



