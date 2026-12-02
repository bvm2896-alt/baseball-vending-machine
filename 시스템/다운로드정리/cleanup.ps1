# 야구자판기 다운로드 정리 — Claude 가 사진 받을 때 만든 묶음 파일만 휴지통으로 보낸다.
# 5분마다 작업 스케줄러가 실행. cleanup_request.txt 가 있으면 거기 적힌 파일을 정리하고,
# 없어도 하루 지난 묶음 파일은 자동 정리. 다른 파일은 이름 규칙에 안 맞으면 절대 안 건드림.
$ErrorActionPreference = 'Continue'
Add-Type -AssemblyName Microsoft.VisualBasic
$dl  = Join-Path $env:USERPROFILE 'Downloads'
$req = Join-Path $PSScriptRoot 'cleanup_request.txt'
$log = Join-Path $PSScriptRoot 'cleanup_log.txt'
$pat = '^([A-Za-z0-9]+_pack[A-Za-z0-9_-]*\.bin|[A-Za-z]{1,6}_pack\d*\.txt|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\.tmp)$'
function Log($m) { Add-Content -LiteralPath $log -Value ("{0}  {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m) -Encoding UTF8 }
function Trash($f) {
  try { [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($f.FullName, 'OnlyErrorDialogs', 'SendToRecycleBin'); Log ("휴지통 " + $f.Name) }
  catch { Log ("실패 " + $f.Name + " : " + $_.Exception.Message) }
}
$recent = (Get-Date).AddMinutes(-2)
if (Test-Path -LiteralPath $req) {
  $names = @(Get-Content -LiteralPath $req -Encoding UTF8 | ForEach-Object { $_.Trim() } | Where-Object { $_ -and $_ -notmatch '[\\/:]' })
  Remove-Item -LiteralPath $req -Force
  Log ("요청 받음: " + $names.Count + "줄")
  foreach ($n in $names) {
    if ($n -eq '*') {
      Get-ChildItem -LiteralPath $dl -File | Where-Object { $_.Name -match $pat -and $_.LastWriteTime -lt $recent } | ForEach-Object { Trash $_ }
      continue
    }
    if ($n -notmatch $pat) { Log ("건너뜀(이름 규칙 아님) " + $n); continue }
    $p = Join-Path $dl $n
    if (Test-Path -LiteralPath $p -PathType Leaf) { Trash (Get-Item -LiteralPath $p) } else { Log ("없음 " + $n) }
  }
}
# 2) 이름을 콕 집은 목록(이미지·zip·json 만) — cleanup_list.txt
$lst = Join-Path $PSScriptRoot 'cleanup_list.txt'
$ext = '\.(jpe?g|png|webp|gif|zip|json)$'
if (Test-Path -LiteralPath $lst) {
  $names = @(Get-Content -LiteralPath $lst -Encoding UTF8 | ForEach-Object { $_.Trim() } | Where-Object { $_ -and $_ -notmatch '[\\/:]' })
  Remove-Item -LiteralPath $lst -Force
  Log ("목록 받음: " + $names.Count + "줄")
  foreach ($n in $names) {
    if ($n -notmatch $ext) { Log ("건너뜀(이미지·zip·json 아님) " + $n); continue }
    $p = Join-Path $dl $n
    if (Test-Path -LiteralPath $p -PathType Leaf) { Trash (Get-Item -LiteralPath $p) } else { Log ("없음 " + $n) }
  }
}
$old = (Get-Date).AddDays(-1)
Get-ChildItem -LiteralPath $dl -File | Where-Object { $_.Name -match $pat -and $_.LastWriteTime -lt $old } | ForEach-Object { Trash $_ }
