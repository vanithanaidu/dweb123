Dark Web Threat Intelligence Dashboard (MVP) - Local Run Instructions
---------------------------------------------------------------
Folder structure:
backend/app/    -> FastAPI backend (run here)
frontend/       -> React frontend (Vite)
Steps to run (local MongoDB):
1. Ensure Python 3.10+, Node 18+, and MongoDB are installed.
2. Start MongoDB server (run `mongod` or use your OS service).
3. Backend:
   cd backend/app
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # mac/Linux:
   source venv/bin/activate
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   uvicorn main:app --reload --host 127.0.0.1 --port 8000
4. Open http://127.0.0.1:8000/docs and POST /ingest/sample to load sample data.
5. Frontend:
   cd frontend
   npm install
   echo "VITE_API_BASE=http://127.0.0.1:8000" > .env.local
   npm run dev
6. Open the Vite URL shown (usually http://127.0.0.1:5173) to view the dashboard.
