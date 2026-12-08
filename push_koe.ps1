# 番組用の再現ページ 第3（口コミ）：指定の時刻の状態に差しかえて、GitHub Pages に送る。
# 使い方：powershell -NoProfile -ExecutionPolicy Bypass -File push_koe.ps1 -N 3
param([Parameter(Mandatory=$true)][int]$N)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$log = Join-Path $PSScriptRoot "push_log.txt"
try {
  Copy-Item "koe\states\$N.html" "koe\index.html" -Force
  git add koe/index.html | Out-Null
  git commit -m "koe state $N" | Out-Null
  git push origin main 2>&1 | Out-Null
  Add-Content $log ("{0}  koe state {1}  ok" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $N)
} catch {
  Add-Content $log ("{0}  koe state {1}  FAIL {2}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $N, $_)
}
