# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): PTV
- Lớp / Level: L2A
- Nhánh thực hiện: C, bộ luật bổ sung và phân tích CUSUM/hồi quy trên sequence 01–04.
- Fork công khai hiện tại: `kieuwangtruong/K5-L2A-Day27-PTV-Fusion-Audit-Student`
- Tên fork theo mẫu nộp: `K5-L2A-DAY27-PTV-FusionAudit`

## Thành viên

Danh sách lấy từ hồ sơ PTV Day 26. Vai trò dưới đây dựa trên phân công Day 26 và chờ nhóm xác nhận cho Day 27. Dùng bí danh khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
| 1 | Nguyễn An Phú | 2A202603037 | Không công khai | P1 | Trưởng guideline, chốt ngưỡng theo phân bố |
| 2 | Nguyễn Minh Nam Hải | 2A202603076 | Không công khai | P2 | Chạy `labkit` và bộ luật, tổng hợp cờ |
| 3 | Trần Xuân Bắc | 2A202603132 | Không công khai | P3 | Trưởng nhật ký, quản lý quỹ 30 lượt |
| 4 | Hà Tiến Trịnh | 2A202603154 | Không công khai | P4 | Trưởng QC, đối chiếu số liệu với quyết định |
| 5 | Kiều Quang Trường | 2A202603205 | Không công khai | P5 | Điều phối, giữ mốc khóa và tổng hợp báo cáo |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Frame 0, track 4 là xe đỗ/chậm (trung vị 0,36 m/s), có 372 điểm LiDAR trong cuboid trên sàn. Track 7 là xe chạy (13,05 m/s), có 380 điểm.
- Sai số chiếu cam01/cam03/cam05 lần lượt là 1,57/1,27/2,94 px ở track 4 và 0,78/2,95/2,27 px ở track 7. Số liệu ở frame 0 cho thấy cuboid có điểm hỗ trợ và hình chiếu gần detection 2D ở cả ba camera. Phần quan sát trực tiếp CVAT chưa thực hiện.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
