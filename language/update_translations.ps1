$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PySideScripts = "D:\Anaconda\envs\APAS\Scripts"
$LUpdate = Join-Path $PySideScripts "pyside6-lupdate.exe"
$LRelease = Join-Path $PySideScripts "pyside6-lrelease.exe"

Push-Location $ProjectRoot
try {
    & $LUpdate `
        "GUI_Files\XXY_UI.ui" `
        "GUI_Files\XXY_UI.py" `
        "GUI_Files\UI_Framework.py" `
        "Torque_Adj_V3.py" `
        -ts `
        "language\app_zh_CN.ts" `
        "language\app_en_US.ts" `
        "language\app_de_DE.ts"

    & $LRelease "language\app_zh_CN.ts" -qm "language\app_zh_CN.qm"
    & $LRelease "language\app_en_US.ts" -qm "language\app_en_US.qm"
    & $LRelease "language\app_de_DE.ts" -qm "language\app_de_DE.qm"
}
finally {
    Pop-Location
}
