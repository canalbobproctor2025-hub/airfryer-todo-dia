# Agenda a postagem automática: 5 Reels por dia (8h, 11h30, 14h, 18h e 21h), todos os dias.
# Uso:      powershell -ExecutionPolicy Bypass -File scripts\agendar.ps1
# Remover:  Unregister-ScheduledTask -TaskName "Airfryer Todo Dia - Postagem" -Confirm:$false
# - Se o PC estiver desligado/dormindo no horário, posta assim que ligar (StartWhenAvailable).
# - Tenta acordar o PC para postar (WakeToRun), se a configuração de energia permitir.

$nome    = "Airfryer Todo Dia - Postagem"
$projeto = Split-Path -Parent $PSScriptRoot
$python  = (Get-Command pythonw.exe -ErrorAction SilentlyContinue).Source
if (-not $python) { $python = "$env:LOCALAPPDATA\Programs\Python\Python312\pythonw.exe" }

$acao = New-ScheduledTaskAction -Execute $python -Argument "scripts\postar.py postar" -WorkingDirectory $projeto
$gatilhos = @("08:00", "11:30", "14:00", "18:00", "21:00") | ForEach-Object { New-ScheduledTaskTrigger -Daily -At $_ }
$config = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 1)

Register-ScheduledTask -TaskName $nome -Action $acao -Trigger $gatilhos -Settings $config `
    -Description "Posta o próximo Reel da fila do @airfryertododia_ (scripts\postar.py)" -Force | Out-Null

Get-ScheduledTask -TaskName $nome | Get-ScheduledTaskInfo | Select-Object TaskName, NextRunTime
