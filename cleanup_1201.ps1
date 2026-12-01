# 12/1 사용자 "야구자판기 폴더에 필요없는것들 다 지워줘" — 고른 것: 한 번 쓴 버튼·재료 / 렌더 중간 조각 / 옛 음성 폴더
$ErrorActionPreference = 'SilentlyContinue'
$R = Split-Path -Parent $MyInvocation.MyCommand.Path
$L = Join-Path $R '야구롱폼'; $V = Join-Path $L '음성'; $W = Join-Path $R '시스템\work'
$items = @()
$items += '재료묶음_쇼츠10편_1130.tar','재료묶음_쇼츠끝줄_1130.tar','재료묶음_쇼츠추가줄_1130.tar','음성_외국인쇼츠10편.cmd','음성_외국인쇼츠끝줄.cmd','음성_쇼츠추가줄.cmd' | % { Join-Path $L $_ }
foreach ($k in '5번줄','고침','산체스','이닝줄','첫음성','추가줄','톤A','톤B','톤C','톤D','한명쯤') { $items += (Join-Path $V "2026-11-27_롱폼${k}_대본.txt"), (Join-Path $V "2026-11-27_롱폼${k}_음성.zip") }
foreach ($k in '10편','끝줄','두산첫줄','추가줄') { $items += Join-Path $V "2026-11-30_외국인쇼츠${k}_대본.txt" }
$items += Join-Path $R '깃충돌해결.cmd'
$items += 'final_8m01.mp4','silent_part0.mp4','ins_b.mp4','ins_bv.mp4','ins_b2.mp4','ins_clip.mp4','silent_raw.mp4','final_out.mp4','silent.mp4','ins_a.mp4','ins_tr.mp4','ins_fl.png','ins_f0.png' | % { Join-Path $W $_ }
Get-ChildItem $W -Directory -Filter 'chunks_*' | % { $items += $_.FullName }
Get-ChildItem $W -Directory -Filter 'voice_*' | ? { ($_.Name -match '^voice_(\d{4}-\d{2}-\d{2})' -and $Matches[1] -lt '2026-11-30') -or $_.Name -like 'voice_2026-11-30_외국인쇼츠*' } | % { $items += $_.FullName }
$n = 0; $mb = 0
foreach ($p in $items) {
  if (Test-Path -LiteralPath $p) {
    $s = (Get-ChildItem -LiteralPath $p -Recurse -File | Measure-Object Length -Sum).Sum; if (-not $s) { $s = (Get-Item -LiteralPath $p).Length }
    Remove-Item -LiteralPath $p -Recurse -Force
    if (-not (Test-Path -LiteralPath $p)) { $n++; $mb += $s / 1MB; Write-Host ('지움: ' + $p.Replace($R + '\', '')) } else { Write-Host ('못 지움(사용 중?): ' + $p) }
  }
}
Write-Host ''; Write-Host ("[OK] {0}개 지움, {1:N0} MB 비움" -f $n, $mb)
# 09:37~09:39 사용자: "내가 직접 누르는 것만 남기고 나머지 너가 제작하는 데 필요한 것들은 내 눈에 안 보이게"
# 시스템·선수이미지·폰트·각 시리즈의 음성·재료·오늘.txt 는 코드가 그 자리(..\선수이미지 등)에서 찾는다 → 옮기면 버튼이 고장 남. 자리는 그대로 두고 '숨김'.
# Claude 가 누르는 버튼(…_자동.cmd·음성만.cmd)은 야구롱폼\클로드용 폴더로 옮김(새 판은 이미 그 폴더에 있음 → 옛 자리 것만 지운다).
$CL = Join-Path $L '클로드용'
foreach ($f in '롱폼검수_자동.cmd','롱폼검수_자동_승인.cmd','롱폼만들기_자동.cmd','롱폼_숏츠만들기_자동.cmd','음성만.cmd') {
  if (Test-Path -LiteralPath (Join-Path $CL $f)) { Remove-Item -LiteralPath (Join-Path $L $f) -Force }
}
function HideExcept($dir, $keep) {
  $c = 0
  Get-ChildItem -LiteralPath $dir -Force | ? { $keep -notcontains $_.Name -and $_.Name -ne '.git' } | % { $_.Attributes = $_.Attributes -bor [IO.FileAttributes]::Hidden; $c++ }
  Write-Host ("[숨김] {0} — {1}개 (보이는 것: {2})" -f (Split-Path $dir -Leaf), $c, ($keep -join ', '))
}
HideExcept $R @('야구롱폼','야구분석','야구순위','야구이슈','깃가져오기.cmd','깃저장.cmd')
HideExcept $L @('롱폼_숏츠만들기.cmd','롱폼검수.cmd','롱폼만들기.cmd','영상')
foreach ($s in '야구분석','야구순위','야구이슈') { HideExcept (Join-Path $R $s) @('지금실행.cmd','영상만다시.cmd','영상') }
Write-Host ''; Write-Host '[OK] 정리 끝 — 숨긴 것을 다시 보려면 시스템\모두보기.cmd'
