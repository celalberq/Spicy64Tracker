param([ValidateSet('all', 'spicy')][string]$App = 'all')
$ErrorActionPreference = 'Stop'
$taskArguments = @('-3',
    (Join-Path $PSScriptRoot 'build.py'),
    '--app',
    $App)
& py @taskArguments
if ($LASTEXITCODE -ne 0) {
    throw 'Build failed.'
}
