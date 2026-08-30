$ProjectPath = Join-Path -Path $PSScriptRoot -ChildPath "src\questboardrpg"

if (-Not (Test-Path -Path $ProjectPath)) {
    Write-Error "Project directory $ProjectPath not found!"
    exit 1
}

Set-Location -Path $ProjectPath

Write-Host "Installing Node.js dependencies for Quest Board RPG..." -ForegroundColor Cyan
npm install

Write-Host "Building React Frontend Assets..." -ForegroundColor Yellow
npm run build

Write-Host "Starting Express Backend Server..." -ForegroundColor Green
# Start the server as a background job or directly
# We will use Start-Process to pop a new window for the server so this script can open the browser.
Start-Process -FilePath "npm" -ArgumentList "start" -NoNewWindow

Write-Host "Waiting for server to spin up..."
Start-Sleep -Seconds 3

Write-Host "Opening Application in default browser..." -ForegroundColor Cyan
Start-Process "http://localhost:3000"
