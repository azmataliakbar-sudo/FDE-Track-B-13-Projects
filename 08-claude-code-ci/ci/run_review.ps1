$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot

$target = Join-Path $root "app\review-target.py"
$criteria = Join-Path $root "review\review-criteria.md"
$schemaPath = Join-Path $root "review\findings-schema.json"
$prior = Join-Path $root "review\prior-findings.json"
$rawReview = Join-Path $root "review\ci-review-raw.json"
$finalReview = Join-Path $root "review\ci-review.json"

$schema = (Get-Content $schemaPath -Raw | ConvertFrom-Json | ConvertTo-Json -Compress -Depth 20)
$criteriaText = Get-Content $criteria -Raw

$prompt = @"
You are an independent pull-request reviewer operating in CI.

Review the target file:
$target

Use these reusable review criteria:

$criteriaText

Review the current target independently.
Do not modify files.
Report every confirmed actionable defect that matches the criteria.
Do not report stylistic preferences, speculation, or duplicate findings.

Return only findings that satisfy the supplied JSON Schema.
"@

Write-Host "Starting bounded Claude review..."

$claudeOutput = & claude `
    -p $prompt `
    --bare `
    --max-turns 6 `
    --output-format json `
    --json-schema $schema `
    --allowedTools "Read" 2>&1

$claudeExitCode = $LASTEXITCODE

$claudeOutput | Set-Content $rawReview

if ($claudeExitCode -ne 0) {
    Write-Error "Claude Code failed with exit code $claudeExitCode"
    exit $claudeExitCode
}

$rawText = Get-Content $rawReview -Raw

$jsonStart = $rawText.IndexOf('{"is_error"')

if ($jsonStart -lt 0) {
    Write-Error "Claude output did not contain a JSON object"
    exit 1
}

$jsonText = $rawText.Substring($jsonStart)

try {
    $envelope = $jsonText | ConvertFrom-Json
}
catch {
    Write-Error "Claude output contained invalid JSON"
    exit 1
}

if ($null -eq $envelope.structured_output) {
    Write-Error "Claude response did not contain structured_output"
    exit 1
}

$structuredJson = $envelope.structured_output | ConvertTo-Json -Depth 20
$structuredPath = Join-Path $root "review\structured-review.json"
$structuredJson | Set-Content $structuredPath

$commandOutput = python (Join-Path $root "ci\suppress_prior_findings.py") `
    $structuredPath `
    $prior

if ($LASTEXITCODE -ne 0) {
    Write-Error "Prior-finding suppression failed"
    exit 1
}

$commandOutput | Set-Content $finalReview

$final = $commandOutput | ConvertFrom-Json
$count = @($final.findings).Count

Write-Host "Unsuppressed findings: $count"

if ($count -gt 0) {
    Write-Host "CI review FAILED: new findings detected."
    exit 1
}

Write-Host "CI review PASSED: no unsuppressed findings."
exit 0



