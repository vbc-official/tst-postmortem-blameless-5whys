<#
.SYNOPSIS
PowerShell runner for standalone skill repository tst-postmortem-blameless-5whys.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tst-postmortem-blameless-5whys'
)

$ErrorActionPreference = 'Stop'
$SkillId = '122'
$SkillSlug = 'tst-postmortem-blameless-5whys'
$RepoUrl = 'https://github.com/vbc-official/tst-postmortem-blameless-5whys.git'

$RequiredInputs = @(
    @{ Field = 'Incident Metadata'; Detail = 'Incident ID, severity, start/detection/mitigation/resolution timestamps (UTC), and affected services.' },
    @{ Field = 'Customer Impact'; Detail = 'Duration, % of requests/users affected, failed transactions, or SLO burn.' },
    @{ Field = 'Event Trail'; Detail = 'Deployments, alerts, Slack/incident channel notes, graphs, and rollback commands.' },
    @{ Field = 'Mitigation & Fix'; Detail = 'How service was restored and what permanent fix was or will be applied.' }
)
$Checklist = @(
    'Blameless postmortem document with executive summary and quantified impact.',
    'Verified UTC timeline with TTD and TTM metrics.',
    '5-Whys analysis reaching systemic code, test, or operational causes.',
    'Prioritized action items with owners, categories (Prevent/Detect/Mitigate), and tracking links.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Blameless Incident Postmortems with 5-Whys and Action Items'
            Category = 'Testing, Debugging & Quality'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
