#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="497"
SKILL_SLUG="ceo-time-audit-decision-matrix"
REPO_URL="https://github.com/vbc-official/ceo-time-audit-decision-matrix.git"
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
  printf '  - %s: %s\n' "Nhật ký lịch làm việc 2 tuần gần nhất" "Toàn bộ các cuộc họp, đầu việc CEO đã dành thời gian trong 10-14 ngày vừa qua."
  printf '  - %s: %s\n' "Danh sách các quyết định đang tồn đọng" "Các đề xuất từ phòng ban đang nằm chờ trên bàn CEO."
  printf '  - %s: %s\n' "Đội ngũ hỗ trợ hiện có" "Trợ lý điều hành (EA), các trưởng phòng/C-level có thể tiếp nhận việc bàn giao."
  printf '  - %s: %s\n' "Giá trị giờ công mục tiêu của CEO" "Ước lượng giá trị mỗi giờ của CEO (ví dụ theo mục tiêu lợi nhuận / 2.000 giờ làm việc năm)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng Kiểm toán thời gian 14 ngày phân loại theo 4 nhóm Ma trận DRIP."
  printf '%s\n' "2. [ ] Danh mục phân quyền quyết định Type 1 (CEO giữ) và Type 2 (Ủy quyền cấp dưới)."
  printf '%s\n' "3. [ ] Mẫu Lịch tuần lý tưởng (Ideal Week) với các khối Deep Work được khóa cứng."
  printf '%s\n' "4. [ ] Mẫu Đề xuất 1-Page Memo chuẩn hóa cho nhân sự khi trình CEO phê duyệt."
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
