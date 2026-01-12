@echo off
REM Run script for Fixed Project (Windows)

echo ==========================================
echo Fixed Project Setup
echo Mutable Default Arguments Bug - FIXED
echo ==========================================
echo.

REM Check Python version
echo Checking Python version...
python --version
echo.

REM Install dependencies (if any)
echo Installing dependencies...
if exist requirements.txt (
    pip install -r requirements.txt
) else (
    echo No dependencies to install
)
echo.

REM Run the main demonstration
echo Running main demonstration...
python main.py
echo.

REM Run tests
echo Running test suite...
python run_tests.py
echo.

echo ==========================================
echo Validation Complete!
echo ==========================================
echo.
echo To run tests individually:
echo   - python tests\test_main.py
echo.
echo To see demonstration:
echo   - python main.py
echo.
pause
