# Lance les évaluations une par une (Windows / PowerShell), sans intervention.
# Les rapports et le journal vont hors du dépôt, dans <dossier personnel>\evals-rapports.
# Usage : powershell -NoProfile -ExecutionPolicy Bypass -File scripts\lancer_evaluations.ps1 [-Test]
#   -Test : liste les cas sans appeler le modèle (--dry-run).
param(
    [string[]]$Fichiers = @('preuve-et-independance', 'methode-generale', 'france-specifique'),
    [switch]$Test
)

$racine = Split-Path -Parent $PSScriptRoot
$sortie = Join-Path $HOME 'evals-rapports'
New-Item -ItemType Directory -Force -Path $sortie | Out-Null
$horodatage = Get-Date -Format 'yyyy-MM-dd_HHmm'
$journal = Join-Path $sortie "$horodatage-journal.txt"
Set-Location $racine

foreach ($fichier in $Fichiers) {
    "=== $fichier : début $(Get-Date -Format 'HH:mm:ss')" | Add-Content -Path $journal -Encoding UTF8
    $rapport = Join-Path $sortie "$horodatage-$fichier.md"
    if ($Test) {
        python -I scripts/run_evals.py --file "$fichier.yaml" --dry-run *>> $journal
    } else {
        python -I scripts/run_evals.py --file "$fichier.yaml" --model sonnet --out $rapport *>> $journal
    }
    "=== $fichier : fin $(Get-Date -Format 'HH:mm:ss'), code $LASTEXITCODE" | Add-Content -Path $journal -Encoding UTF8
}
"=== terminé $(Get-Date -Format 'HH:mm:ss')" | Add-Content -Path $journal -Encoding UTF8
