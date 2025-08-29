@echo off
title AI Agent Commander - Frontend Development
color 0A

echo.
echo ================================================================
echo                    AI AGENT COMMANDER FRONTEND                  
echo ================================================================
echo.
echo Starting development server...
echo.

echo 🔧 Building frontend assets...
npm run build

echo.
echo 🚀 Starting server...
echo.
echo 💀 Frontend: http://localhost:9999
echo 🔥 Backend API: http://localhost:9999/api
echo 🔧 Health Check: http://localhost:9999/health
echo.
echo Press Ctrl+C to stop the server
echo.

npm start
