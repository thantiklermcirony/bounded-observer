#Requires -Version 7.4
param([string] $Originals = (Join-Path (Split-Path -Parent $PSScriptRoot) 'transfer-plan'))
$ErrorActionPreference = 'Stop'
function Read-TimestampFile([string] $Name) {
    return [ReadOnlyMemory[byte]]::new([IO.File]::ReadAllBytes((Join-Path $PSScriptRoot $Name)))
}
$bytes = Read-TimestampFile 'manifest.tsq'
$req = $null
$n = 0
if (-not [Security.Cryptography.Pkcs.Rfc3161TimestampRequest]::TryDecode($bytes, [ref]$req, [ref]$n) -or $n -ne $bytes.Length) { throw 'Invalid request' }
$response = Read-TimestampFile 'manifest.tsr'
$token = $req.ProcessResponse($response,[ref]$n)
if ($n -ne $response.Length) { throw 'Trailing data' }
$cms = $token.AsSignedCms()
$cms.CheckSignature($true)
$cert = $cms.SignerInfos[0].Certificate
$root = [Security.Cryptography.X509Certificates.X509Certificate2]::CreateFromPem((Get-Content (Join-Path $PSScriptRoot 'cacert.pem') -Raw))
$leaf = [Security.Cryptography.X509Certificates.X509Certificate2]::CreateFromPem((Get-Content (Join-Path $PSScriptRoot 'tsa.crt') -Raw))
if ($cert.Thumbprint -ne $leaf.Thumbprint) { throw 'Wrong signing certificate' }
$chain = [Security.Cryptography.X509Certificates.X509Chain]::new()
$chain.ChainPolicy.RevocationMode = 'NoCheck'
$chain.ChainPolicy.TrustMode = 'CustomRootTrust'
$chain.ChainPolicy.DisableCertificateDownloads = $true
$chain.ChainPolicy.VerificationTime = $token.TokenInfo.Timestamp.UtcDateTime
[void]$chain.ChainPolicy.CustomTrustStore.Add($root)
[void]$chain.ChainPolicy.ApplicationPolicy.Add([Security.Cryptography.Oid]::new('1.3.6.1.5.5.7.3.8'))
if (-not $chain.Build($cert)) { throw ($chain.ChainStatus.StatusInformation -join ', ') }
$manifest = Join-Path $PSScriptRoot 'SHA256SUMS.txt'
$actual = (Get-FileHash -LiteralPath $manifest -Algorithm SHA256).Hash
if ($token.TokenInfo.HashAlgorithmId.Value -ne '2.16.840.1.101.3.4.2.1' -or $actual -ne [Convert]::ToHexString($token.TokenInfo.GetMessageHash().ToArray())) { throw 'Manifest mismatch' }
Write-Output ("Signature, request, chain and manifest verified. Time " + $token.TokenInfo.Timestamp.UtcDateTime.ToString('o'))
Write-Output ('Included trust anchor SHA256 (DER) ' + $root.GetCertHashString('SHA256'))
Write-Output 'Verify this root separately. Certificate revocation is not checked.'
$lines = @(Get-Content -LiteralPath $manifest)
if ($lines.Count -ne 3) { throw 'Unexpected manifest length' }
foreach ($line in $lines) {
    if ($line -notmatch '^([0-9a-fA-F]{64})  ([A-Za-z0-9._-]+)$') { throw 'Bad manifest' }
    $expected, $name = $Matches[1], $Matches[2]
    if ((Get-FileHash -LiteralPath (Join-Path $Originals $name) -Algorithm SHA256).Hash -ne $expected) { throw "Mismatch for $name" }
    Write-Output "Verified $name"
}


