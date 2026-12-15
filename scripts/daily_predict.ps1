# Daily job: score yesterday's forecast and predict the next US trading day.
# Registered in Windows Task Scheduler as "QNE-GAN daily forecast" (07:00 IST, after the US close).
# Run by hand any time:  powershell -ExecutionPolicy Bypass -File scripts\daily_predict.ps1
$ErrorActionPreference = "Continue"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$log = Join-Path $root "predictions\run.log"
New-Item -ItemType Directory -Force (Join-Path $root "predictions") | Out-Null
$env:PYTHONIOENCODING = "utf-8"
"===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') IST =====" | Out-File $log -Append -Encoding utf8
& "C:\Users\mohit\anaconda3\python.exe" -m qnegan.cli predict --out results/finance_v3_dev *>&1 |
    ForEach-Object { "$_" } | Out-File $log -Append -Encoding utf8
"exit code $LASTEXITCODE" | Out-File $log -Append -Encoding utf8
