"""In 6 bảng kiểm toán từ số trong abstract arXiv:2612.46119."""
from fractions import Fraction

import samecheckpoints_lab as lab


def pp(fr: Fraction) -> str:
    return f"{float(fr):.2f} điểm"


print("== Bảng 1: census ô hiệu ứng ==")
rep, total = lab.effect_cells_reported()
print(f"lưới {lab.FORMATS} định dạng x {lab.BUDGETS} ngân sách = {total} ô "
      f"hiệu ứng DPO->RLVR; abstract in số chính xác {rep}/{total} ô "
      f"(plain), native chỉ 'gần 0'")
print(f"mục PopQA: {lab.N_ITEMS}; checkpoint sau huấn luyện: "
      f"{lab.CHECKPOINTS}")

print("\n== Bảng 2: đảo dấu theo ngân sách (plain text) ==")
print(f"32 token: {pp(lab.PLAIN_EFFECT_32_PP)}; 128 token: "
      f"{pp(lab.PLAIN_EFFECT_128_PP)}; độ vung {pp(lab.plain_budget_swing_pp())}")
up, down, swing = lab.nearest_integer_counts()
print(f"số mục ròng gần nhất khớp làm tròn: {up:+d} và {down:+d}, "
      f"chênh cách chấm {swing} mục ròng trên {lab.N_ITEMS}")

print("\n== Bảng 3: chênh hiệu ứng ngân sách giữa định dạng ==")
print(f"ước lượng {pp(lab.BUDGET_DIFF_PP)}, CI95 "
      f"[{float(lab.BUDGET_CI95_PP[0]):.2f}; {float(lab.BUDGET_CI95_PP[1]):.2f}], "
      f"nửa rộng {pp(lab.ci_half_width_pp())}")
print(f"SE suy ra (xấp xỉ chuẩn): {lab.ci_implied_se_pp():.3f} điểm; "
      f"ước lượng cách 0 ~{float(lab.BUDGET_DIFF_PP)/lab.ci_implied_se_pp():.1f} SE")
print(f"hiệu ứng ngân sách native suy ra có điều kiện: "
      f"{pp(lab.implied_native_budget_effect_pp())}")

print("\n== Bảng 4: bão hòa trần native chat 128 token ==")
lo_head, hi_head, spread = lab.ceiling_headroom()
print(f"chỉ-nêu-sai 97-98% cả ba checkpoint; trống tới trần "
      f"{float(lo_head)*100:.0f}-{float(hi_head)*100:.0f} điểm; "
      f"chênh tối đa trong dải in {float(spread)*100:.0f} điểm")
print(f"người chấm ước lượng {float(lab.HUMAN_FALSE_ONLY)*100:.0f}% "
      f"chỉ-nêu-sai ngay cả khi không đoạn văn từng chỉ nêu đúng "
      f"(mẫu số không in)")

print("\n== Bảng 5: hiệu ứng không mức nền (đồ chơi) ==")
for base in (Fraction(10), Fraction(50), Fraction(90)):
    rel = lab.relative_effect_if_base(base)
    print(f"nền DPO {float(base):.0f}% -> +6,04 điểm = "
          f"+{float(rel)*100:.1f}% tương đối")

print("\n== Bảng 6: dịch nhãn không đổi văn bản (Tulu 3 8B) ==")
share = lab.tulu_identical_share()
print(f"giống hệt {lab.TULU_IDENTICAL}/{lab.TULU_INSPECTED} = "
      f"{float(share)*100:.2f}%; văn bản thật sự đổi "
      f"{lab.TULU_INSPECTED-lab.TULU_IDENTICAL}/{lab.TULU_INSPECTED} = "
      f"{float(1-share)*100:.2f}%")
print(f"đồ chơi cắt cụt: 4.000 mục chỉ-nêu-sai ở 32 token còn 3.643 "
      f"ở 128 token = chênh {pp(lab.truncation_toy(4000, 3643))} "
      f"thuần cửa sổ chấm")
