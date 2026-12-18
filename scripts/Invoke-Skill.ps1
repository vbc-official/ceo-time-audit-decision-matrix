<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-time-audit-decision-matrix.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-time-audit-decision-matrix'
)

$ErrorActionPreference = 'Stop'
$SkillId = '497'
$SkillSlug = 'ceo-time-audit-decision-matrix'
$RepoUrl = 'https://github.com/vbc-official/ceo-time-audit-decision-matrix.git'

$RequiredInputs = @(
    @{ Field = 'Nhật ký lịch làm việc 2 tuần gần nhất'; Detail = 'Toàn bộ các cuộc họp, đầu việc CEO đã dành thời gian trong 10-14 ngày vừa qua.' },
    @{ Field = 'Danh sách các quyết định đang tồn đọng'; Detail = 'Các đề xuất từ phòng ban đang nằm chờ trên bàn CEO.' },
    @{ Field = 'Đội ngũ hỗ trợ hiện có'; Detail = 'Trợ lý điều hành (EA), các trưởng phòng/C-level có thể tiếp nhận việc bàn giao.' },
    @{ Field = 'Giá trị giờ công mục tiêu của CEO'; Detail = 'Ước lượng giá trị mỗi giờ của CEO (ví dụ theo mục tiêu lợi nhuận / 2.000 giờ làm việc năm).' }
)
$Checklist = @(
    'Bảng Kiểm toán thời gian 14 ngày phân loại theo 4 nhóm Ma trận DRIP.',
    'Danh mục phân quyền quyết định Type 1 (CEO giữ) và Type 2 (Ủy quyền cấp dưới).',
    'Mẫu Lịch tuần lý tưởng (Ideal Week) với các khối Deep Work được khóa cứng.',
    'Mẫu Đề xuất 1-Page Memo chuẩn hóa cho nhân sự khi trình CEO phê duyệt.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
