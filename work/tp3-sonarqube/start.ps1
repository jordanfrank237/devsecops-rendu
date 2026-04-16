Set-Location $PSScriptRoot
docker compose up -d
Write-Host "SonarQube en démarrage... URL: http://127.0.0.1:9000"
