# Deploy Daily Hub to Render via GitHub
$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path $PSScriptRoot -Parent
Set-Location $ProjectRoot

$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

Write-Host ""
Write-Host "=== Daily Hub Cloud Deploy ===" -ForegroundColor Cyan
Write-Host ""

# Step 1: GitHub auth
gh auth status 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Log in to GitHub first (browser will open):" -ForegroundColor Yellow
    gh auth login -h github.com -p https -w
}

# Step 2: Push to GitHub
$remote = git remote get-url origin 2>$null
if (-not $remote) {
    Write-Host "Creating GitHub repo 'daily-hub'..." -ForegroundColor Cyan
    gh repo create daily-hub --public --source=. --remote=origin --push
} else {
    Write-Host "Pushing to GitHub..." -ForegroundColor Cyan
    git push -u origin master 2>$null
    if ($LASTEXITCODE -ne 0) { git push -u origin main 2>$null }
}

$repoUrl = gh repo view --json url -q ".url"
Write-Host ""
Write-Host "Code pushed to: $repoUrl" -ForegroundColor Green
Write-Host ""
Write-Host "=== Final step: Deploy on Render ===" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Open https://dashboard.render.com/select-repo?type=blueprint"
Write-Host "2. Connect GitHub (if asked) and select your 'daily-hub' repo"
Write-Host "3. Click Apply — Render reads render.yaml automatically"
Write-Host "4. Wait ~5 minutes for build"
Write-Host ""
Write-Host "After deploy, add this env var in Render dashboard:" -ForegroundColor Yellow
Write-Host "   CSRF_TRUSTED_ORIGINS = https://YOUR-APP-NAME.onrender.com"
Write-Host ""
Write-Host "Optional (keep data forever): add free DATABASE_URL from neon.tech" -ForegroundColor Yellow
Write-Host ""
