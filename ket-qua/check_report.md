# Kiểm định sequence 01–04 · Day 27

Nhóm PTV chạy 11 luật trên 80 frame, thu được **13 cờ** ở sequence 01, 03 và 04. Sau khi gộp các cờ trùng, có **7 phát hiện được đối chiếu bằng số liệu**. Nhóm dùng 0/30 lượt mở ảnh trong phần này. [Nhật ký](audit_log.csv)

## Bảng cờ

| Luật | Sequence | Cờ báo | Đã xem CVAT | Đúng qua CVAT | Sai qua CVAT | Precision CVAT |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `calib_step` | 01 | 1 | 0 | 0 | 0 | Chưa tính |
| `moving_only` | 03 | 1 | 0 | 0 | 0 | Chưa tính |
| `size_plausible` | 04 | 1 | 0 | 0 | 0 | Chưa tính |
| `size_drift` / `yaw_flip` | 01, 03 | 2 | 0 | 0 | 0 | Chưa tính |
| `implied_speed` | 03 | 2 | 0 | 0 | 0 | Chưa tính |
| `no_support` | 04 | 1 | 0 | 0 | 0 | Chưa tính |
| `calib_cusum` | 01 | 1 | 0 | 0 | 0 | Chưa tính |
| `extrinsic_step` | 01 | 1 | 0 | 0 | 0 | Chưa tính |
| `sync_lag` | 03 | 1 | 0 | 0 | 0 | Chưa tính |
| `id_swap` | 03 | 1 | 0 | 0 | 0 | Chưa tính |
| `oversized_support` | 04 | 1 | 0 | 0 | 0 | Chưa tính |

Độ phủ trên tập đối chiếu số liệu là **7/7 phát hiện** trong bảng dưới. Đây là độ phủ trên các phát hiện đã đối chiếu được ở 01–04. Recall theo tập lỗi xác nhận bằng mắt chưa tính vì chưa có mẫu quan sát CVAT. [Cờ 01](flags_01.csv) · [Cờ 02](flags_02.csv) · [Cờ 03](flags_03.csv) · [Cờ 04](flags_04.csv)

## Phát hiện và đối chứng

| Seq | Đơn vị và frame | Mã | Đối chiếu bằng số liệu |
| --- | --- | --- | --- |
| 01 | cam03, 8–19 | SNS | Trung vị độ lệch xe đỗ tăng 1,37 → 18,71 px và xe chạy 2,89 → 20,53 px. Ngoại tham số xoay 0,90° từ frame 8. CUSUM báo frame 8 với mức tăng trung vị 16,8 px, k = 3,0 px, h = 13,1 px. |
| 01 | Track 3, 10–19 | LBL | Chiều dài cuboid tăng 4,35 → 5,44 m (25%). Khoảng phân vị 1–99% của điểm hỗ trợ theo chiều dài ở frame 10 vẫn 4,35 m với 352 điểm. |
| 03 | cam05, 0–9 và mẫu quét 3–16 | PRC | Ở 0–9, trung vị xe đỗ 1,93 px và xe chạy 12,48 px. Trên 38 cặp cùng quan sát được ở cả bảy dịch frame, dùng cuboid tại frame LiDAR t+2 cho ảnh t giảm trung vị 7,81 → 1,48 px, tương đương lệch 0,20 s. |
| 03 | Track 2, 6–9 | LBL | Bước yaw 180° ở ranh giới vào/ra đoạn, trong khi bước tâm lớn nhất cả track 1,13 m/s, phù hợp xe đứng yên hoặc dịch rất chậm. |
| 03 | Track 4 và 6, chuyển tiếp 11→12 | LBL | Giữ ID cho bước nhảy 84,46 và 84,44 m/s. Ghép chéo hai tâm liền frame giảm khoảng cách lớn nhất xuống 0,10 m. Kiểm nối lại từ frame 12. |
| 04 | Track 5, 0–19 | LBL | Cuboid dài 9,50 m, vượt giới hạn 6,0 m. Frame 10 có 357 điểm hỗ trợ với khoảng phân vị 1–99% theo chiều dài là 4,77 m. Trung vị tỉ số toàn đoạn là 0,50. |
| 04 | Track 90, 4–11 | MDL | Có 0 điểm LiDAR trên sàn trong 8/8 frame hiện diện. Mã MDL là giả thuyết box ma từ pre-label. Cần kiểm nguồn sinh nhãn để phân biệt với LBL. |

Đối chứng hiệu chỉnh cam03 seq01 dùng K gốc và ngoại tham số frame 0 cho các frame 8–19. Trung vị 48 cặp xe đỗ giảm **18,71 → 2,24 px**. Hai ZIP để so cùng frame nằm ở `../d27-cvat/seq01.zip` và `../d27-cvat/seq01-cam03-reference.zip`. Số **1,10°** từ `calib_step` là góc quy đổi từ độ lệch ảnh ở tiêu cự 1000 px. Góc xoay đọc trực tiếp từ log là **0,90°**.

## Xe đỗ, xe chạy và hồi quy

Số quan sát là cặp cuboid chiếu được và detection 2D gần nhất trong cổng ghép. Hồi quy `y = a × v + b` dùng một trung vị px mỗi track trong từng cửa sổ. Hệ số a dùng đơn vị px/(m/s), b dùng px. Track đỗ/chậm có v ≤ 1 m/s.

| Seq | Cam | Frame | Đỗ px (n) | Chạy px (n) | Số track | a | b |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 01 | cam01 | 0–19 | 2,41 (120) | 2,01 (69) | 10 | −0,03 | 2,68 |
| 01 | cam03 | 0–7 | 1,37 (32) | 2,89 (32) | 8 | 0,09 | 1,73 |
| 01 | cam03 | 8–19 | 18,71 (48) | 20,53 (37) | 8 | −0,19 | 20,77 |
| 01 | cam05 | 0–19 | 2,44 (100) | 2,15 (60) | 9 | 0,01 | 2,65 |
| 02 | cam01 | 0–19 | 1,70 (100) | 2,31 (70) | 9 | 0,04 | 2,16 |
| 02 | cam03 | 0–19 | 1,60 (60) | 3,06 (71) | 7 | 0,10 | 1,91 |
| 02 | cam05 | 0–19 | 2,07 (80) | 2,50 (60) | 8 | 0,06 | 2,44 |
| 03 | cam01 | 0–19 | 2,19 (120) | 1,71 (69) | 10 | −0,01 | 2,77 |
| 03 | cam03 | 0–19 | 2,05 (80) | 2,23 (69) | 8 | 0,06 | 2,06 |
| 03 | cam05 | 0–9 | 1,93 (50) | 12,48 (35) | 9 | 2,79 | −0,69 |
| 03 | cam05 | 10–19 | 2,13 (50) | 4,98 (26) | 8 | 2,50 | 1,56 |
| 04 | cam01 | 0–19 | 2,58 (120) | 2,09 (76) | 10 | −0,14 | 3,95 |
| 04 | cam03 | 0–19 | 1,79 (60) | 2,92 (76) | 7 | 0,07 | 2,06 |
| 04 | cam05 | 0–19 | 3,08 (80) | 2,31 (63) | 8 | −0,11 | 4,04 |

Cam03 seq01 có hệ số chặn tăng **1,73 → 20,77 px** trong khi độ dốc gần 0 so với sai số quan sát. Cam05 seq03 có độ dốc **2,79 px/(m/s)** ở 0–9, xe đỗ vẫn gần 2 px. Tốc độ ảnh còn phụ thuộc khoảng cách, góc nhìn và ghép detection. Ước lượng 0,20 s dựa trên quét dịch frame và dùng cùng 38 mẫu cho mỗi dịch.

## Sequence 02 và thử ngưỡng lỏng

Sequence 02 có **0 cờ** với cấu hình của nhóm. Trung vị sai số xe đỗ của ba camera là 1,60–2,07 px, độ dốc 0,04–0,10 px/(m/s). Quét dịch frame cho cả ba camera có cực tiểu tại dịch 0, với trung vị 1,91–2,33 px. Khi thử giảm `moving_px` còn 3,5 px và `calib_min_frames` còn 2, `moving_only` báo cam03, frame 1–2, chênh 4,1 px. Đối chiếu số liệu không ủng hộ lệch đồng bộ. Cấu hình chính giữ 6 px và 3 frame để loại cờ thử này. [Ngưỡng thực hành](thresholds.yaml)

## Vị trí có thể dùng để đối chiếu bằng mắt

Bảng dự kiến gồm 9 lượt. Nhiều cờ cùng frame và camera có thể dùng chung một lượt. Khi thực sự mở ảnh, ghi một dòng trong nhật ký cho mỗi bộ sequence, frame và camera mới.

| Seq | Frame | Cam | Track | Đối chiếu |
| --- | ---: | --- | ---: | --- |
| 01 | 7 | cam03 | 4 | Mốc trước bước xoay calibration |
| 01 | 8 | cam03 | 4 | So xe đỗ track 4 với xe chạy track 7, dùng chung cho ba cờ calibration |
| 01 | 10 | cam01 | 3 | Cuboid 5,44 m và cụm điểm dài khoảng 4,35 m |
| 03 | 4 | cam05 | 7 | So xe chạy với xe đỗ để kiểm cả `moving_only` và `sync_lag` |
| 03 | 7 | cam01 | 2 | Kiểm hướng mũi xe trong đoạn lật 180° |
| 03 | 11 | cam03 | 4 | Vị trí hai xe trước chuyển tiếp |
| 03 | 12 | cam03 | 6 | Vị trí hai xe sau chuyển tiếp, dùng chung cho hai cờ tốc độ và cờ ghép chéo |
| 04 | 10 | cam01 | 5 | Đối chiếu cuboid 9,50 m và điểm hỗ trợ |
| 04 | 7 | cam01 | 90 | Đối chiếu cuboid 0 điểm với ảnh |

## AI prelabel

PointPillars nuScenes chạy cục bộ trên LiDAR, dùng ngưỡng điểm tin cậy 0,1. Đối chiếu một-một cùng frame với cuboid bàn giao bằng BEV IoU ≥ 0,50 cho **117/118 đề xuất ghép được**, trên 808 cuboid bàn giao. Đây là mức trùng khớp với nhãn bàn giao để chọn mẫu đối chiếu.

| Sequence | Đề xuất AI | Ghép được | Không ghép | Cuboid bàn giao | Frame AI không báo |
| --- | ---: | ---: | ---: | ---: | ---: |
| 01 | 26 | 26 | 0 | 200 | 3 |
| 02 | 23 | 23 | 0 | 200 | 1 |
| 03 | 36 | 35 | 1 | 200 | 1 |
| 04 | 33 | 33 | 0 | 208 | 2 |

Đề xuất seq03 frame 14 có score 0,228, hỗ trợ 688 điểm và IoU tốt nhất 0,430 với track 7. Cần kiểm mẫu này trước khi chấp nhận nhãn mới. Kết quả mô hình nằm trong `local/prelabel/` và dùng để đối chiếu độc lập với lô gốc.
