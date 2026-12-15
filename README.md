# ChemLab — Engineering Chemistry Lab

A responsive React/Vite frontend and FastAPI backend for eight Engineering Chemistry experiments. The frontend sends calculation inputs to the backend API. The repository includes eight interactive experiment modules and API documentation.

## Experiments
1. Water hardness (EDTA titration)
2. Boiler treatment (simplified lime-soda estimate)
3. Lubricant properties
4. Polymer classification
5. Electronic configuration (first 20 elements)
6. Wavelength to frequency and wavenumber conversion
7. Beer-Lambert law concentration
8. IR functional-group identification

## Local setup
Backend: `cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8000`
Frontend: `cd web-app && npm install && npm run dev`
Create `web-app/.env` with `VITE_API_URL=http://localhost:8000`.
API docs: `http://localhost:8000/docs`.

## Deployment
**Render backend:** create a Web Service from this repository. Use root directory `backend`, build command `pip install -r requirements.txt`, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`; health check `/health`. A `render.yaml` is included.

**Vercel frontend:** import this repository, set root directory to `web-app`, framework Vite, build command `npm run build`, output `dist`. Add environment variable `VITE_API_URL` with the Render service URL (no trailing slash), then redeploy.

## API
`GET /health`, `GET /api/experiments`, `POST /api/calculate`.

## Academic note
Boiler-treatment calculation is a simplified educational estimate, not an industrial dosing recommendation. IR peak ranges are indicative. Confirm formulas and outputs against the laboratory manual and instructor's conventions.
