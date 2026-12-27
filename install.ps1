<#
.SYNOPSIS
Cross-tool PowerShell installer for autopilot skills.
Supports: antigravity, claude, codex, cursor, all
#>
param(
    [ValidateSet("antigravity", "claude", "codex", "cursor", "all")]
    [string]$Tool = "antigravity",
    [ValidateSet("global", "project")]
    [string]$Scope = "global",
    [string]$Target = (Get-Location).Path,
    [string]$Skills = "",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$SkillsSrc = Join-Path $PSScriptRoot "skills"

function Get-DestPath([string]$t) {
    if ($Scope -eq "global") {
        switch ($t) {
            "antigravity" { return Join-Path $env:USERPROFILE ".gemini\config\skills" }
            "claude"      { return Join-Path $env:USERPROFILE ".claude\skills" }
            "codex"       { return Join-Path $env:USERPROFILE ".agents\skills" }
            "cursor"      { return Join-Path $env:USERPROFILE ".claude\skills" }
        }
    } else {
        switch ($t) {
            "antigravity" { return Join-Path $Target ".agents\skills" }
            "claude"      { return Join-Path $Target ".claude\skills" }
            "codex"       { return Join-Path $Target ".agents\skills" }
            "cursor"      { return Join-Path $Target ".claude\skills" }
        }
    }
}

$Tools = if ($Tool -eq "all") { @("antigravity", "claude", "codex", "cursor") } else { @($Tool) }

if ($Skills) {
    $Selected = $Skills.Split(",") | ForEach-Object { $_.Trim() } | Where-Object { $_ }
    foreach ($name in $Selected) {
        if (-not (Test-Path (Join-Path $SkillsSrc "$name\SKILL.md"))) {
            throw "Skill not found: $name"
        }
    }
} else {
    $Selected = Get-ChildItem -Path $SkillsSrc -Directory |
        Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } |
        Select-Object -ExpandProperty Name
}

$SeenDests = @{}
foreach ($t in $Tools) {
    $Dest = Get-DestPath $t
    if ($SeenDests.ContainsKey($Dest)) {
        Write-Host "[skip] $t shares destination $Dest"
        continue
    }
    $SeenDests[$Dest] = $true
    Write-Host "[tool] $t -> $Dest ($($Selected.Count) skills)"
    foreach ($name in $Selected) {
        $Src = Join-Path $SkillsSrc $name
        $Out = Join-Path $Dest $name
        if ($DryRun) {
            Write-Host "  [dry-run] copy $Src -> $Out"
        } else {
            New-Item -ItemType Directory -Force -Path $Dest | Out-Null
            if (Test-Path $Out) { Remove-Item -Recurse -Force $Out }
            Copy-Item -Recurse -Path $Src -Destination $Out
        }
    }
}
Write-Host "Done."
