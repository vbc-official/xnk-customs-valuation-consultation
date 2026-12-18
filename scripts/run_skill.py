#!/usr/bin/env python3
"""Python runner and input validator for xnk-customs-valuation-consultation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "262",
  "slug": "xnk-customs-valuation-consultation",
  "title": "Chuẩn bị hồ sơ tham vấn giá tính thuế hải quan và chứng minh giá thực",
  "description": "Hướng dẫn chuẩn bị hồ sơ chứng minh trị giá giao dịch thực tế theo 6 phương pháp xác định trị giá hải quan, giải trình khi bị nghi ngờ giá khai báo thấp hơn cơ sở dữ liệu giá (GTT02) và bảo vệ quyền lợi tại buổi tham vấn giá.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông báo nghi vấn trị giá của Hải quan",
      "detail": "Mức giá tham chiếu trên cơ sở dữ liệu giá hải quan và lý do nghi vấn."
    },
    {
      "field": "Bộ hồ sơ thương mại đầy đủ",
      "detail": "Sales Contract, PO, Commercial Invoice, B/L, thư chào giá/đàm phán giá qua email."
    },
    {
      "field": "Chứng từ thanh toán ngân hàng",
      "detail": "Điện chuyển tiền T/T (SWIFT MT103), L/C, sao kê ngân hàng khớp số tiền thanh toán."
    },
    {
      "field": "Hồ sơ kế toán & bán hàng nội địa (nếu có)",
      "detail": "Sổ sách hạch toán công nợ, hóa đơn bán ra trong nước để chứng minh không có thỏa thuận ngầm."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân tích căn cứ bác bỏ hoặc nghi vấn trị giá của Hải quan",
      "actions": [
        "Xem xét lý do nghi vấn: do giá khai báo thấp hơn cơ sở dữ liệu giá của hàng giống hệt/tương tự, do có quan hệ đặc biệt (công ty mẹ - con), hay do thiếu điều kiện áp dụng Phương pháp 1 (Trị giá giao dịch).",
        "Xác định thời hạn tham vấn (thường trong vòng 5 ngày làm việc kể từ ngày thông báo) để kịp thời chuẩn bị hồ sơ."
      ]
    },
    {
      "stepTitle": "Tập hợp chuỗi chứng từ chứng minh 'Tính khách quan và Trung thực của giá'",
      "actions": [
        "Chuẩn bị toàn bộ chuỗi chứng từ liên kết chặt chẽ: Bảng chào giá (Quotation) -> Email đàm phán chiết khấu -> Sales Contract -> Invoice -> B/L -> Chứng từ thanh toán qua ngân hàng (MT103).",
        "Nếu có giảm giá (Discount), chứng minh khoản giảm giá được lập thành văn bản trước khi xếp hàng và áp dụng công khai theo sản lượng/cấp đại lý."
      ]
    },
    {
      "stepTitle": "Soạn Công văn giải trình trị giá tính thuế",
      "actions": [
        "Giải thích rõ sự khác biệt kỹ thuật, thương hiệu, xuất xứ, cấp độ thương mại (bán buôn vs bán lẻ) hoặc thời điểm mua hàng khiến giá của doanh nghiệp khác với giá tham chiếu trên hệ thống hải quan.",
        "Khẳng định đủ 4 điều kiện áp dụng Phương pháp 1 (Trị giá giao dịch)."
      ]
    },
    {
      "stepTitle": "Tham dự buổi Tham vấn giá (hoặc Tham vấn một lần)",
      "actions": [
        "Cử người nắm rõ cả nghiệp vụ XNK lẫn tài chính kế toán tham dự, trình bày nhất quán và nộp bản sao y bộ chứng từ thanh toán.",
        "Nếu bị bác bỏ Phương pháp 1, yêu cầu hải quan tuân thủ tuần tự Phương pháp 2 đến 6 và ghi rõ căn cứ pháp lý vào Biên bản tham vấn."
      ]
    },
    {
      "stepTitle": "Xử lý kết quả sau tham vấn",
      "actions": [
        "Nếu được chấp nhận giá khai báo: lưu biên bản cho các lần nhập sau (nếu cùng hợp đồng/điều kiện có thể xin Tham vấn một lần).",
        "Nếu bị ấn định thuế: kiểm tra tính hợp lý; nếu có đủ bằng chứng xác thực nhưng vẫn bị ấn định sai, thực hiện quyền khiếu nại theo Luật Khiếu nại."
      ]
    }
  ],
  "rules": [
    "Thứ tự 6 phương pháp xác định trị giá hải quan bắt buộc áp dụng tuần tự: (1) Trị giá giao dịch -> (2) Hàng giống hệt -> (3) Hàng tương tự -> (4) Khấu trừ -> (5) Tính toán -> (6) Suy luận.",
    "Giá tham chiếu trên Cơ sở dữ liệu giá của Hải quan chỉ là căn cứ để NGHI VẤN và kiểm tra, KHÔNG phải là căn cứ pháp lý trực tiếp để bác bỏ trị giá giao dịch thực tế.",
    "Nếu doanh nghiệp chứng minh được 4 điều kiện áp dụng Phương pháp 1 (không hạn chế quyền định đoạt, giá không phụ thuộc điều kiện khác, không phải nộp thêm khoản tiền sau khi bán, không có quan hệ đặc biệt làm ảnh hưởng giá), hải quan phải chấp nhận giá khai báo."
  ],
  "pitfalls": [
    "Chỉ mang Hợp đồng và Invoice đi tham vấn mà thiếu Chứng từ thanh toán qua ngân hàng (MT103/sao kê) và email đàm phán.",
    "Mua hàng qua công ty liên kết (cùng tập đoàn) nhưng không chuẩn bị hồ sơ chứng minh quan hệ đặc biệt không làm ảnh hưởng đến giá giao dịch.",
    "Cử nhân viên giao nhận hiện trường không nắm rõ giá cả và điều khoản tài chính đi tham vấn, dẫn đến trả lời mâu thuẫn và bị bác giá ngay lập tức."
  ],
  "checklist": [
    "Bộ hồ sơ chứng minh trị giá giao dịch theo chuẩn Thông tư 39/2015/TT-BTC và 60/2019/TT-BTC.",
    "Mẫu Công văn giải trình sự khác biệt giá so với mức giá tham chiếu.",
    "Bộ câu hỏi giả định và phương án trả lời trong buổi Tham vấn giá.",
    "Checklist điều kiện áp dụng cơ chế Tham vấn một lần cho các lô hàng lặp lại."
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
