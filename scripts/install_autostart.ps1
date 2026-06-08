# Adds Daily Hub to Windows Startup (runs automatically when you log in).
$ProjectRoot = Split-Path $PSScriptRoot -Parent
$StartScript = Join-Path $ProjectRoot "scripts\start_app.ps1"
$StartupFolder = [Environment]::GetFolderPath("Startup")
$ShortcutPath = Join-Path $StartupFolder "Daily Hub.lnk"

$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = "powershell.exe"
$Shortcut.Arguments = "-WindowStyle Hidden -ExecutionPolicy Bypass -File `"$StartScript`""
$Shortcut.WorkingDirectory = $ProjectRoot
$Shortcut.Description = "My Daily Hub — personal planner app"
$Shortcut.Save()

Write-Host "Installed! Daily Hub will start automatically when you log in." -ForegroundColor Green
Write-Host "Shortcut: $ShortcutPath"
Write-Host ""
Write-Host "To remove later: delete 'Daily Hub' from Startup folder."
Write-Host "  Win+R -> shell:startup"
