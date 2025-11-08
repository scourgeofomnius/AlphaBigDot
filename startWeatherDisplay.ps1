function Check-Process {
    param (
        [string]$processName,
        [string]$filePath
    )

    if ((Get-Process -Name $processName -ErrorAction SilentlyContinue) -eq $null) {
        Write-Host "$processName is not running. Starting $processName..."
        Start-Process -FilePath "$filePath"
        Start-Sleep -Seconds 10
    } else {
        Write-Host "$processName is already running."
    }
}


Check-Process -processName "Asopc" -filePath "C:\Scripts\WeatherDisplay.exe"