#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="262"
SKILL_SLUG="xnk-customs-valuation-consultation"
REPO_URL="https://github.com/vbc-official/xnk-customs-valuation-consultation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông báo nghi vấn trị giá của Hải quan" "Mức giá tham chiếu trên cơ sở dữ liệu giá hải quan và lý do nghi vấn."
  printf '  - %s: %s\n' "Bộ hồ sơ thương mại đầy đủ" "Sales Contract, PO, Commercial Invoice, B/L, thư chào giá/đàm phán giá qua email."
  printf '  - %s: %s\n' "Chứng từ thanh toán ngân hàng" "Điện chuyển tiền T/T (SWIFT MT103), L/C, sao kê ngân hàng khớp số tiền thanh toán."
  printf '  - %s: %s\n' "Hồ sơ kế toán & bán hàng nội địa (nếu có)" "Sổ sách hạch toán công nợ, hóa đơn bán ra trong nước để chứng minh không có thỏa thuận ngầm."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ hồ sơ chứng minh trị giá giao dịch theo chuẩn Thông tư 39/2015/TT-BTC và 60/2019/TT-BTC."
  printf '%s\n' "2. [ ] Mẫu Công văn giải trình sự khác biệt giá so với mức giá tham chiếu."
  printf '%s\n' "3. [ ] Bộ câu hỏi giả định và phương án trả lời trong buổi Tham vấn giá."
  printf '%s\n' "4. [ ] Checklist điều kiện áp dụng cơ chế Tham vấn một lần cho các lô hàng lặp lại."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
