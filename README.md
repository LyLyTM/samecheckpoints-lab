# samecheckpoints-lab

Kiểm toán định lượng abstract arXiv:2612.46119 — *Same Checkpoints,
Opposite Conclusions: How Evaluation Choices Shape Measured Evidence
Use Across Post-Training* (Md Arid Hasan, Sayeed Shafayet Chowdhury,
Syed Ishtiaque Ahmed, nộp 29/12/2026). Chỉ đọc abstract chính thức,
không chạy mô hình gốc; số hữu tỉ chính xác bằng `Fraction`, thư viện
chuẩn thuần.

## Khẳng định gốc trong abstract

Hậu huấn luyện có làm mô hình dễ lặp lại đáp án sai trong đoạn văn hơn
không? Nhóm tác giả thử OLMo 2 7B trên **4.798 mục PopQA** với hai
định dạng prompt và hai giới hạn sinh. Với plain text, tỉ lệ phản hồi
chỉ nêu đáp án sai **tăng 6,04 điểm phần trăm** từ DPO sang RLVR ở
**32 token**; chấm cùng continuation ở **128 token** thì **giảm 1,40
điểm**. Với native chat, cả hai thay đổi đều gần 0. Hiệu ứng ngân
sách chênh nhau **7,46 điểm** giữa hai định dạng (CI95 **[6,65;
8,27]**). Ở native chat 128 token, cả ba checkpoint sau huấn luyện
chỉ nêu đáp án sai trên **97–98%** mục; ngay cả khi checkpoint từng
chỉ nêu đáp án đúng lúc không có đoạn văn, người chấm ước lượng nó
chỉ nêu đáp án sai **89%** thời gian. Prompt có mời dùng đoạn văn.
Trên Tülu 3 8B, chấm theo đáp án riêng của từng checkpoint có thể đổi
nhãn văn bản không đổi: trong **53** ca dịch nhãn được kiểm tra, **46**
ca có phản hồi đoạn văn giống hệt. Abstract không in mức nền plain
text, hai số native chat chính xác, tỉ lệ cắt cụt, mẫu số của 89%,
số người chấm/đồng thuận, hay kết quả từng checkpoint ngoài dải
97–98%.

## Phát hiện

- **Đảo dấu nằm trọn trong cửa sổ chấm:** độ vung plain text là
  6,04 − (−1,40) = **7,44 điểm** khi chỉ đổi ngân sách chấm 32 → 128
  token trên cùng continuation. Quy ra số mục ròng gần nhất khớp làm
  tròn trên 4.798 mục: **+290 mục** ở 32 token, **−67 mục** ở 128
  token — chênh **357 mục ròng** đổi trạng thái chỉ vì cửa sổ chấm
  dài gấp 4. Kết luận "RLVR làm mô hình dễ tin đoạn văn hơn / ít hơn"
  đều rút được từ cùng checkpoint tùy ngân sách.
- **Số native "gần 0" suy ra được, nhưng chỉ có điều kiện:** nếu 7,46
  điểm là hiệu ứng ngân sách plain trừ native thì hiệu ứng ngân sách
  native = 7,44 − 7,46 = **−0,02 điểm**, khớp "gần 0". Abstract không
  in công thức hay hai hiệu ứng native riêng lẻ, nên đây là kiểm tra
  nhất quán, không thay được số gốc.
- **CI rất hẹp so với độ vung:** CI95 [6,65; 8,27] nửa rộng 0,81 điểm;
  SE suy ra theo xấp xỉ chuẩn ~0,413 điểm, ước lượng cách 0 khoảng
  **18 SE**. Bất định lấy mẫu không phải vấn đề ở đây — lựa chọn
  thiết kế đánh giá mới là nguồn đảo kết luận, đúng luận điểm bài.
- **Chỉ 2/4 ô hiệu ứng có số:** lưới 2 định dạng × 2 ngân sách cho 4
  hiệu ứng DPO→RLVR; abstract in số chính xác cho 2 ô plain, 2 ô
  native chỉ mô tả "gần 0". Mức nền từng checkpoint chỉ có một dải
  97–98% (native, 128 token).
- **"Gần 0" ở native chat một phần là bão hòa trần:** khi tỉ lệ
  chỉ-nêu-sai đã 97–98% ở cả ba checkpoint, khoảng trống tới trần
  100% chỉ còn **2–3 điểm** và chênh tối đa trong dải in là 1 điểm.
  Hiệu ứng không thể lớn theo chiều tăng dù hậu huấn luyện có tác
  động thật; prompt mời dùng đoạn văn đẩy hệ vào vùng bão hòa này.
- **Hiệu ứng không mức nền:** +6,04 điểm tương thích với nền DPO 10%
  (tăng tương đối 60,4%), 50% (+12,1%) hay 90% (+6,7%). Abstract
  không in nền plain nên độ lớn thực tế của đảo dấu không đọc được
  từ abstract.
- **89% không mẫu số:** tỉ lệ người chấm ước lượng là có điều kiện
  trên tập con "từng chỉ nêu đúng khi không có đoạn văn", nhưng cỡ
  tập con, số người chấm và đồng thuận giữa người chấm đều không in.
- **Đổi nhãn không đổi văn bản chiếm đa số:** 46/53 = **86,79%** ca
  dịch nhãn Tülu 3 có phản hồi giống hệt; chỉ 7/53 = 13,21% kèm thay
  đổi văn bản thật. Đo "dịch chuyển bằng chứng" bằng đáp án riêng
  từng checkpoint chủ yếu đo chính thước đo.

## Chạy

```bash
python3 benchmark.py          # 6 bảng kiểm toán
python3 -m unittest -v        # 11 test
```

## English summary

Quantitative audit of the arXiv:2612.46119 abstract using exact
`Fraction` arithmetic, standard library only. The plain-text
DPO→RLVR effect swings 7.44 points (+6.04 at 32 tokens, −1.40 at 128)
on the same continuations — about 357 net items of 4,798 flipping
status purely from the scoring window. The implied native-chat budget
effect is −0.02 points if the reported 7.46-point cross-format
difference is plain minus native. Only 2 of 4 effect cells carry exact
numbers, the native-chat "near zero" partly reflects a 97–98% ceiling
(2–3 points of headroom), the plain-text base rate is unreported, the
89% human estimate has no denominator, and 46/53 = 86.79% of inspected
Tülu 3 label shifts involved identical text.
