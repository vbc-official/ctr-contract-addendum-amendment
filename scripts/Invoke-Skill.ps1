<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-contract-addendum-amendment.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-contract-addendum-amendment'
)

$ErrorActionPreference = 'Stop'
$SkillId = '121'
$SkillSlug = 'ctr-contract-addendum-amendment'
$RepoUrl = 'https://github.com/vbc-official/ctr-contract-addendum-amendment.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin Hợp đồng gốc'; Detail = 'Số hợp đồng, tên hợp đồng, ngày ký và các Phụ lục trước đó (nếu có).' },
    @{ Field = 'Thông tin Hai Bên'; Detail = 'Tên pháp nhân, MST, người đại diện (cập nhật nếu có thay đổi địa chỉ/người đại diện so với hợp đồng gốc).' },
    @{ Field = 'Các Điều khoản cần sửa đổi'; Detail = 'Chỉ rõ Điều/Khoản nào trong hợp đồng gốc bị thay thế, sửa đổi hoặc bổ sung.' },
    @{ Field = 'Nội dung thay đổi cụ thể'; Detail = 'Giá mới, phạm vi mới, tiến độ mới hoặc thời hạn gia hạn mới.' },
    @{ Field = 'Thời điểm áp dụng thay đổi'; Detail = 'Ngày bắt đầu áp dụng mức giá mới/tiến độ mới (không ảnh hưởng các đợt đã nghiệm thu trước đó).' }
)
$Checklist = @(
    'Phụ lục hợp đồng sửa đổi/bổ sung/gia hạn đúng thể thức pháp lý.',
    'Dẫn chiếu chính xác Điều/Khoản được sửa đổi và thời điểm bắt đầu áp dụng.',
    'Điều khoản bảo lưu hiệu lực các phần còn lại và thứ tự ưu tiên áp dụng.',
    'Xử lý rõ ràng vấn đề miễn/giữ phạt vi phạm (nếu là phụ lục gia hạn tiến độ).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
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
