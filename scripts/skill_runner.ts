import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
