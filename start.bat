@echo off
chcp 65001 >nul
echo ========================================
echo 医保政策智能问答助手 - 统一项目启动
echo ========================================
echo.

echo [1/3] 启动 RAGFlow 服务...
cd /d "%~dp0ragflow\docker"
docker-compose up -d
if %errorlevel% neq 0 (
    echo ❌ RAGFlow 启动失败
    pause
    exit /b 1
)
echo ✅ RAGFlow 服务已启动

echo.
echo [2/3] 激活虚拟环境...
cd /d "%~dp0"
call .venv\Scripts\activate.bat

echo.
echo [3/3] 启动前端界面...
cd app\frontend
start http://localhost:8080
python -m http.server 8080

pause