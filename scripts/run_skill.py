#!/usr/bin/env python3
"""Python runner and input validator for ctr-contract-addendum-amendment."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "121",
  "slug": "ctr-contract-addendum-amendment",
  "title": "Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng",
  "description": "Soạn thảo Phụ lục sửa đổi, bổ sung hợp đồng (Contract Addendum/Amendment) nhằm điều chỉnh đơn giá, thay đổi phạm vi công việc, gia hạn thời gian thực hiện/hiệu lực hợp đồng mà vẫn giữ nguyên tính pháp lý liên tục của hợp đồng gốc.",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Hợp đồng gốc",
      "detail": "Số hợp đồng, tên hợp đồng, ngày ký và các Phụ lục trước đó (nếu có)."
    },
    {
      "field": "Thông tin Hai Bên",
      "detail": "Tên pháp nhân, MST, người đại diện (cập nhật nếu có thay đổi địa chỉ/người đại diện so với hợp đồng gốc)."
    },
    {
      "field": "Các Điều khoản cần sửa đổi",
      "detail": "Chỉ rõ Điều/Khoản nào trong hợp đồng gốc bị thay thế, sửa đổi hoặc bổ sung."
    },
    {
      "field": "Nội dung thay đổi cụ thể",
      "detail": "Giá mới, phạm vi mới, tiến độ mới hoặc thời hạn gia hạn mới."
    },
    {
      "field": "Thời điểm áp dụng thay đổi",
      "detail": "Ngày bắt đầu áp dụng mức giá mới/tiến độ mới (không ảnh hưởng các đợt đã nghiệm thu trước đó)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Rà soát điều khoản Sửa đổi và Gia hạn trong Hợp đồng gốc",
      "actions": [
        "Kiểm tra xem Hợp đồng gốc có quy định điều kiện sửa đổi (ví dụ: phải lập thành văn bản có chữ ký người đại diện) và số thứ tự Phụ lục hiện tại.",
        "Kiểm tra xem hợp đồng gốc còn hiệu lực hay đã hết hạn (nếu đã hết hạn thì nên ký hợp đồng mới hoặc ghi rõ hiệu lực hồi tố nếu phù hợp)."
      ]
    },
    {
      "stepTitle": "Xác định cấu trúc 'Sửa đổi trực tiếp' (Redline-style) từng Điều khoản",
      "actions": [
        "Trích dẫn chính xác số Điều, Khoản của Hợp đồng gốc cần sửa đổi (ví dụ: 'Sửa đổi Khoản 2.1 Điều 2 của Hợp đồng số ... như sau:').",
        "Viết lại toàn bộ nội dung mới của Khoản đó để tránh hiểu nhầm khi ghép văn bản."
      ]
    },
    {
      "stepTitle": "Quy định rõ Thời điểm áp dụng và Miễn trừ phạt quá khứ (nếu gia hạn)",
      "actions": [
        "Nếu điều chỉnh giá: Nêu rõ giá mới áp dụng cho các đơn hàng/kỳ dịch vụ kể từ ngày DD/MM/YYYY, các đơn hàng trước ngày này vẫn giữ giá cũ.",
        "Nếu gia hạn tiến độ bị trễ: Thỏa thuận rõ việc gia hạn này có đồng nghĩa với việc Bên Mua miễn phạt vi phạm chậm tiến độ cho giai đoạn trước hay không."
      ]
    },
    {
      "stepTitle": "Cài đặt Điều khoản Bảo lưu hiệu lực Hợp đồng gốc",
      "actions": [
        "Khẳng định tất cả các điều khoản khác của Hợp đồng gốc và các Phụ lục trước đây không được sửa đổi tại Phụ lục này vẫn giữ nguyên giá trị pháp lý.",
        "Quy định thứ tự ưu tiên áp dụng: Nếu có mâu thuẫn giữa Hợp đồng gốc và Phụ lục này thì áp dụng theo Phụ lục mới nhất."
      ]
    },
    {
      "stepTitle": "Kiểm tra Thẩm quyền ký và Liên kết chứng từ kế toán",
      "actions": [
        "Đảm bảo Phụ lục được ký bởi Người đại diện theo pháp luật hoặc người được ủy quyền hợp lệ của cả hai bên.",
        "Đính kèm Phụ lục vào bộ hồ sơ hợp đồng gốc để kế toán đối chiếu khi xuất/nhận hóa đơn theo mức giá mới."
      ]
    }
  ],
  "rules": [
    "Đánh số Phụ lục: Phụ lục số 01/PLHĐ-[Số HĐ gốc] hoặc Phụ lục 01 sửa đổi, bổ sung Hợp đồng số [X].",
    "Điều khoản ưu tiên văn bản: 'Trong trường hợp có sự khác biệt giữa nội dung Phụ lục này và Hợp đồng chính, nội dung tại Phụ lục này sẽ được ưu tiên áp dụng đối với các vấn đề được điều chỉnh tại đây.'",
    "Hợp đồng đã hết hạn: Không nên dùng Phụ lục gia hạn cho hợp đồng đã hết hiệu lực quá lâu; nên ký Hợp đồng mới để đảm bảo chặt chẽ pháp lý."
  ],
  "pitfalls": [
    "Viết Phụ lục sửa đổi chung chung mà không chỉ rõ sửa Điều nào, Khoản nào của Hợp đồng gốc, tạo ra hai điều khoản mâu thuẫn nhau cùng tồn tại.",
    "Gia hạn tiến độ giao hàng nhưng không nói rõ có miễn phạt chậm tiến độ của kỳ trước hay không, dẫn đến tranh chấp khấu trừ tiền khi thanh toán.",
    "Ký Phụ lục điều chỉnh giá nhưng quên cập nhật thông tin thay đổi người đại diện hoặc địa chỉ xuất hóa đơn mới của doanh nghiệp."
  ],
  "checklist": [
    "Phụ lục hợp đồng sửa đổi/bổ sung/gia hạn đúng thể thức pháp lý.",
    "Dẫn chiếu chính xác Điều/Khoản được sửa đổi và thời điểm bắt đầu áp dụng.",
    "Điều khoản bảo lưu hiệu lực các phần còn lại và thứ tự ưu tiên áp dụng.",
    "Xử lý rõ ràng vấn đề miễn/giữ phạt vi phạm (nếu là phụ lục gia hạn tiến độ)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
