@echo off
echo Starting Personal Website with Docker...
echo.
echo Building and starting containers...
docker-compose up --build -d

echo.
echo Website is starting up...
echo Once ready, open your browser and go to: http://localhost:5000
echo.
echo To view logs: docker-compose logs -f web
echo To stop: docker-compose down
echo.
pause
