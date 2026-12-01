# 야구자판기 폴더와 시리즈 폴더(야구롱폼·야구분석·야구순위·야구이슈)에서 숨긴 것을 다시 보이게
$R = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
foreach ($d in @($R) + ('야구롱폼','야구분석','야구순위','야구이슈' | % { Join-Path $R $_ })) {
  Get-ChildItem -LiteralPath $d -Force | ? { $_.Name -ne '.git' } | % { $_.Attributes = $_.Attributes -band (-bnot [IO.FileAttributes]::Hidden) }
}
Write-Host '[OK] 숨긴 것을 다시 보이게 했어요'
