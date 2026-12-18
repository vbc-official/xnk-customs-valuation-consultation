<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-customs-valuation-consultation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-customs-valuation-consultation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '262'
$SkillSlug = 'xnk-customs-valuation-consultation'
$RepoUrl = 'https://github.com/vbc-official/xnk-customs-valuation-consultation.git'

$RequiredInputs = @(
    @{ Field = 'Thông báo nghi vấn trị giá của Hải quan'; Detail = 'Mức giá tham chiếu trên cơ sở dữ liệu giá hải quan và lý do nghi vấn.' },
    @{ Field = 'Bộ hồ sơ thương mại đầy đủ'; Detail = 'Sales Contract, PO, Commercial Invoice, B/L, thư chào giá/đàm phán giá qua email.' },
    @{ Field = 'Chứng từ thanh toán ngân hàng'; Detail = 'Điện chuyển tiền T/T (SWIFT MT103), L/C, sao kê ngân hàng khớp số tiền thanh toán.' },
    @{ Field = 'Hồ sơ kế toán & bán hàng nội địa (nếu có)'; Detail = 'Sổ sách hạch toán công nợ, hóa đơn bán ra trong nước để chứng minh không có thỏa thuận ngầm.' }
)
$Checklist = @(
    'Bộ hồ sơ chứng minh trị giá giao dịch theo chuẩn Thông tư 39/2015/TT-BTC và 60/2019/TT-BTC.',
    'Mẫu Công văn giải trình sự khác biệt giá so với mức giá tham chiếu.',
    'Bộ câu hỏi giả định và phương án trả lời trong buổi Tham vấn giá.',
    'Checklist điều kiện áp dụng cơ chế Tham vấn một lần cho các lô hàng lặp lại.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn bị hồ sơ tham vấn giá tính thuế hải quan và chứng minh giá thực'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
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
