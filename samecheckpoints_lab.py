"""Kiểm toán định lượng abstract arXiv:2612.46119 (Same Checkpoints,
Opposite Conclusions).

Chỉ dùng số trong abstract chính thức: OLMo 2 7B trên 4.798 mục PopQA,
2 định dạng prompt x 2 giới hạn sinh (32/128 token); plain text tỉ lệ
chỉ nêu đáp án sai tăng 6,04 điểm phần trăm từ DPO sang RLVR ở 32 token
nhưng giảm 1,40 điểm khi chấm cùng continuation ở 128 token; native
chat cả hai thay đổi gần 0; hiệu ứng ngân sách chênh 7,46 điểm giữa hai
định dạng (CI95 [6,65; 8,27]); native chat 128 token cả ba checkpoint
sau huấn luyện chỉ nêu đáp án sai trên 97-98% mục; người chấm ước lượng
89% ngay cả khi checkpoint từng chỉ nêu đáp án đúng khi không có đoạn
văn; trên Tulu 3 8B, 46/53 ca dịch nhãn được kiểm tra có phản hồi đoạn
văn giống hệt nhau. Mọi tỉ lệ dùng Fraction chính xác; mô hình đồ chơi
được ghi rõ là đồ chơi.
"""
from fractions import Fraction

N_ITEMS = 4798
PLAIN_EFFECT_32_PP = Fraction(604, 100)    # +6,04 điểm phần trăm
PLAIN_EFFECT_128_PP = Fraction(-140, 100)  # -1,40 điểm
BUDGET_DIFF_PP = Fraction(746, 100)        # chênh hiệu ứng ngân sách
BUDGET_CI95_PP = (Fraction(665, 100), Fraction(827, 100))
NATIVE_128_FALSE_ONLY = (Fraction(97, 100), Fraction(98, 100))
HUMAN_FALSE_ONLY = Fraction(89, 100)
TULU_IDENTICAL = 46
TULU_INSPECTED = 53
CHECKPOINTS = 3
FORMATS = 2
BUDGETS = 2


def plain_budget_swing_pp() -> Fraction:
    """Độ vung của hiệu ứng DPO->RLVR plain text khi ngân sách đổi
    32 -> 128 token: 6,04 - (-1,40) = 7,44 điểm, và đổi dấu."""
    return PLAIN_EFFECT_32_PP - PLAIN_EFFECT_128_PP


def implied_native_budget_effect_pp() -> Fraction:
    """Hiệu ứng ngân sách native chat suy ra NẾU 7,46 điểm là
    (hiệu ứng ngân sách plain) - (hiệu ứng ngân sách native):
    7,44 - 7,46 = -0,02 điểm, khớp mô tả "gần 0" trong abstract.
    Abstract không in công thức hay hai số native, nên đây là suy ra
    có điều kiện về dấu/định nghĩa, không phải số gốc."""
    return plain_budget_swing_pp() - BUDGET_DIFF_PP


def net_items_for_pp(pp: Fraction) -> Fraction:
    """Số mục ròng tương ứng một chênh lệch điểm phần trăm trên
    4.798 mục (nếu mẫu số chung đúng 4.798 cho cả hai checkpoint)."""
    return pp * N_ITEMS / 100


def nearest_integer_counts():
    """Số nguyên mục ròng gần nhất khớp hai hiệu ứng plain đã làm tròn:
    +6,04 điểm ~ +290 mục (290/4798 = 6,0442%), -1,40 điểm ~ -67 mục
    (67/4798 = 1,3964%). Chênh giữa hai cách chấm là 357 mục ròng."""
    up = round(float(net_items_for_pp(PLAIN_EFFECT_32_PP)))
    down = round(float(net_items_for_pp(PLAIN_EFFECT_128_PP)))
    return up, down, up - down


def ci_half_width_pp() -> Fraction:
    """Nửa độ rộng CI95 của chênh hiệu ứng ngân sách: 0,81 điểm."""
    return (BUDGET_CI95_PP[1] - BUDGET_CI95_PP[0]) / 2


def ci_implied_se_pp() -> float:
    """SE suy ra nếu CI95 là ước lượng +- 1,96*SE (xấp xỉ chuẩn):
    0,81/1,96 ~ 0,413 điểm, tức ước lượng cách 0 khoảng 18 SE.
    Abstract không in phương pháp CI nên chỉ là thang độ."""
    return float(ci_half_width_pp()) / 1.96


def effect_cells_reported():
    """Ô hiệu ứng DPO->RLVR trong lưới 2 định dạng x 2 ngân sách = 4 ô.
    Abstract in số chính xác cho 2 ô plain; 2 ô native chỉ mô tả
    "gần 0" không con số. Mức nền (tỉ lệ từng checkpoint) chỉ in một
    dải 97-98% cho native 128 token."""
    return 2, FORMATS * BUDGETS


def ceiling_headroom():
    """Khoảng trống tới trần 100% khi tỉ lệ chỉ-nêu-sai đã 97-98%:
    chỉ còn 2-3 điểm, và chênh lệch tối đa giữa ba checkpoint trong
    cùng dải in là 1 điểm (chưa tính làm tròn). "Gần 0" ở native chat
    một phần là hệ quả bão hòa trần, không nhất thiết là ổn định."""
    lo, hi = NATIVE_128_FALSE_ONLY
    return 1 - hi, 1 - lo, hi - lo


def relative_effect_if_base(base_pct: Fraction) -> Fraction:
    """Đồ chơi mức nền: +6,04 điểm là tăng tương đối bao nhiêu nếu tỉ
    lệ DPO nền là base_pct%. Abstract không in mức nền plain nên
    10% -> +60,4% tương đối và 90% -> +6,7% đều tương thích."""
    return PLAIN_EFFECT_32_PP / base_pct


def tulu_identical_share() -> Fraction:
    """Tỉ lệ ca dịch nhãn Tulu 3 có văn bản giống hệt: 46/53 ~ 86,8%.
    Chỉ 7/53 ~ 13,2% ca dịch nhãn kèm thay đổi văn bản thật."""
    return Fraction(TULU_IDENTICAL, TULU_INSPECTED)


def truncation_toy(false_only_32: int, false_only_128: int) -> Fraction:
    """Đồ chơi cơ chế cắt cụt trên 4.798 mục: nếu chấm ở 32 token có
    false_only_32 mục chỉ-nêu-sai và chấm cùng continuation ở 128
    token còn false_only_128, chênh lệch điểm phần trăm thuần do cửa
    sổ chấm là (a-b)/4798*100. Không cần mô hình thay đổi gì."""
    return Fraction(false_only_32 - false_only_128, N_ITEMS) * 100


def rounding_interval_2dp_pp(value: Fraction):
    """Khoảng giá trị thật nếu số in 2 chữ số thập phân đã làm tròn."""
    half = Fraction(5, 1000)
    return value - half, value + half
