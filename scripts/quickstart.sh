#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="121"
SKILL_SLUG="ctr-contract-addendum-amendment"
REPO_URL="https://github.com/vbc-official/ctr-contract-addendum-amendment.git"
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
  printf '  - %s: %s\n' "Thông tin Hợp đồng gốc" "Số hợp đồng, tên hợp đồng, ngày ký và các Phụ lục trước đó (nếu có)."
  printf '  - %s: %s\n' "Thông tin Hai Bên" "Tên pháp nhân, MST, người đại diện (cập nhật nếu có thay đổi địa chỉ/người đại diện so với hợp đồng gốc)."
  printf '  - %s: %s\n' "Các Điều khoản cần sửa đổi" "Chỉ rõ Điều/Khoản nào trong hợp đồng gốc bị thay thế, sửa đổi hoặc bổ sung."
  printf '  - %s: %s\n' "Nội dung thay đổi cụ thể" "Giá mới, phạm vi mới, tiến độ mới hoặc thời hạn gia hạn mới."
  printf '  - %s: %s\n' "Thời điểm áp dụng thay đổi" "Ngày bắt đầu áp dụng mức giá mới/tiến độ mới (không ảnh hưởng các đợt đã nghiệm thu trước đó)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Phụ lục hợp đồng sửa đổi/bổ sung/gia hạn đúng thể thức pháp lý."
  printf '%s\n' "2. [ ] Dẫn chiếu chính xác Điều/Khoản được sửa đổi và thời điểm bắt đầu áp dụng."
  printf '%s\n' "3. [ ] Điều khoản bảo lưu hiệu lực các phần còn lại và thứ tự ưu tiên áp dụng."
  printf '%s\n' "4. [ ] Xử lý rõ ràng vấn đề miễn/giữ phạt vi phạm (nếu là phụ lục gia hạn tiến độ)."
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
