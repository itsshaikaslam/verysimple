# VerySimple Blog Generator

![Application Architecture](/app_architecture_infographic.png)

A full-stack AI-powered blog generation application built with React, FastAPI, Celery, Redis, and PostgreSQL. It uses Google's Gemini AI to generate comprehensive blog posts from simple one-liner topics.

## Features

- **AI-Powered Generation**: Uses Google's Gemini 2.5 Flash model for high-quality content.
- **Asynchronous Processing**: Celery & Redis handle long-running generation tasks without blocking the UI.
- **Modern UI**: Built with React, Vite, and Tailwind CSS for a clean, responsive experience.
- **Robust Backend**: FastAPI provides a high-performance API with PostgreSQL for data persistence.
- **Containerized**: Fully Dockerized for easy deployment and consistency.

## Tech Stack

- **Frontend**: React 18, Vite 5, Tailwind CSS 3.3.5
- **Backend**: Python 3.11, FastAPI, SQLAlchemy
- **AI**: Google Generative AI (Gemini 2.5 Flash)
- **Task Queue**: Celery 5.3, Redis 7
- **Database**: PostgreSQL 15
- **Infrastructure**: Docker, Docker Compose

## Prerequisites

- [Docker](https://www.docker.com/get-started) and [Docker Compose](https://docs.docker.com/compose/install/) installed.
- A [Google AI Studio](https://aistudio.google.com/) API Key.

## Installation & Deployment

1. **Clone the repository:**
   ```bash
   git clone https://github.com/itsshaikaslam/verysimple.git
   cd verysimple
   ```

2. **Configure Environment Variables:**
   Create a `.env` file in the root directory:
   ```bash
   # .env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

3. **Build and Run with Docker Compose:**
   ```bash
   docker-compose up --build -d
   ```
   This command will build the images and start all 5 services (frontend, backend, worker, redis, db).

4. **Verify Deployment:**
   Check if all containers are running:
   ```bash
   docker ps
   ```
   You should see `frontend`, `backend`, `worker`, `redis`, and `db` containers up and running.

## How to Use

1. **Open the Application:**
   Navigate to [http://localhost:5173](http://localhost:5173) in your browser.

2. **Generate a Blog Post:**
   - Enter a topic in the input field (e.g., "The future of AI in healthcare").
   - Click the **"Generate Blog Post"** button.

3. **View Results:**
   - The application will show a loading state while the AI processes your request.
   - Once complete, the generated blog post will appear below in formatted Markdown.

## Troubleshooting

- **API Key Error:** If you see an API key error, ensure your `GOOGLE_API_KEY` in `.env` is valid and has access to the `gemini-2.5-flash` model. After updating `.env`, restart containers:
  ```bash
  docker-compose restart backend worker
  ```

- **Database Connection Error:** If the backend fails to connect to the database on first run, wait a few seconds. The services are configured with `restart: always` and will automatically reconnect once the database is ready.

- **Tailwind CSS Issues:** If styles are missing, ensure you are using the pinned versions in `package.json` (Tailwind v3.3.5) as v4 is not yet fully supported in this setup.

## Project Structure & File Descriptions

Understanding the codebase is crucial for maintenance and extension. Here is a detailed breakdown of the project structure and the purpose of each file:

### Root Directory
- **`docker-compose.yml`**: The orchestrator. Defines all 5 services (frontend, backend, worker, redis, db), their dependencies, networking, ports, and environment variable injection. It ensures the entire stack spins up with one command.
- **`.env`**: Stores sensitive configuration secrets like the `GOOGLE_API_KEY`. This file is excluded from version control for security.

### Backend (`/backend`)
The backend is built with Python and FastAPI.

- **`Dockerfile`**: Instructions for Docker to build the backend image. It installs Python dependencies and sets up the runtime environment.
- **`requirements.txt`**: Lists all Python libraries required, such as `fastapi`, `celery`, `sqlalchemy`, and `google-generativeai`.
- **`/app`**: Contains the source code.
    - **`main.py`**: The entry point of the API. It initializes the FastAPI app, configures CORS, and defines the API endpoints (`/generate`, `/status`).
    - **`worker.py`**: The Celery worker configuration. It defines the `create_blog_task` which runs in the background to handle the time-consuming AI generation process.
    - **`agent.py`**: The AI logic layer. It uses the Google GenAI SDK to communicate with the Gemini model and generate the blog content.
    - **`models.py`**: Defines the database schema using SQLAlchemy. The `BlogTask` model represents a blog generation request in the database.
    - **`database.py`**: Handles the database connection setup (Engine and SessionLocal) using SQLAlchemy.

### Frontend (`/frontend`)
The frontend is a Single Page Application (SPA) built with React and Vite.

- **`Dockerfile`**: Instructions to build the frontend image. It installs Node.js dependencies and runs the Vite development server.
- **`package.json`**: Defines the project metadata, scripts (dev, build), and dependencies (React, Tailwind, Axios).
- **`vite.config.js`**: Configuration for the Vite build tool. It sets up the React plugin and development server options (host, port).
- **`tailwind.config.js`**: Configuration for Tailwind CSS. It specifies which files to scan for class names (`content` array).
- **`postcss.config.js`**: Configuration for PostCSS, required to process Tailwind CSS.
- **`/src`**: Contains the React source code.
    - **`main.jsx`**: The entry point of the React application. It mounts the `App` component to the DOM.
    - **`App.jsx`**: The main component. It contains the entire UI logic: the input form, the API calls to the backend, the polling logic for task status, and the markdown display.
    - **`index.css`**: The global CSS file. It imports the Tailwind CSS directives (`@tailwind base`, etc.) to make the utility classes available.

## License

MIT
