# Starts Daily Hub — runs migrations then serves on all network interfaces.
$ProjectRoot = Split-Path $PSScriptRoot -Parent
Set-Location $ProjectRoot

$ip = (Get-NetIPAddress -AddressFamily IPv4 |
    Where-Object { $_.InterfaceAlias -notmatch "Loopback" -and $_.IPAddress -notlike "169.*" } |
    Select-Object -First 1).IPAddress

if (-not $ip) { $ip = "127.0.0.1" }

$env:DAILY_HUB_LOCAL = "true"
$env:ALLOWED_HOSTS = "*"
$env:CSRF_TRUSTED_ORIGINS = "http://127.0.0.1:8000,http://localhost:8000,http://${ip}:8000"
$env:DEBUG = "true"

Write-Host ""
Write-Host "  Daily Hub starting..." -ForegroundColor Cyan
Write-Host "  PC:      http://127.0.0.1:8000" -ForegroundColor Green
Write-Host "  Phone:   http://${ip}:8000  (same Wi-Fi)" -ForegroundColor Green
Write-Host ""

python manage.py migrate --no-input
python -m gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 2
