#Requires -Version 7.4
$ErrorActionPreference='Stop'
foreach ($group in 'release','protocol','round-A','round-B','extension','orders','deploy','handover','notes','noon'){
    Write-Output ("Checking " + $group)
    & (Join-Path $PSScriptRoot ($group+'-stamp/verify.ps1'))
}
$entries = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'release/supporting.sha256')
foreach ($entry in $entries) {
    if ($entry -notmatch '^([0-9a-f]{64})  ([A-Za-z0-9._/-]+)$') {throw 'Invalid digest entry'}
    $want=$Matches[1]
    $name=$Matches[2]
    if ($name.Contains('..') -or $name.StartsWith('/')) {throw 'Invalid entry path'}
    $p=Join-Path $PSScriptRoot $name
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash -ne $want){throw "Digest mismatch $name"}
}
Write-Output ("Checked all 10 signed manifests and "+$entries.Count+" supporting files.")
