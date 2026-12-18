#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
