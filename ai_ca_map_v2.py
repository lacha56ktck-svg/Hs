# AI CÁ MẬP – BINANCE EDITION V1
# By ChatGPT + Bạn

def phan_tich_coin(coin, gia, oi, funding, volume):
    print("\n===== AI CÁ MẬP PHÂN TÍCH =====")

    # 1. XU HƯỚNG
    if volume > 1000000:
        xu_huong = "Có dòng tiền lớn"
    else:
        xu_huong = "Thanh khoản yếu"

    # 2. PHÂN TÍCH OI (Open Interest)
    if oi > 0:
        oi_text = "OI tăng → Có người mới vào"
    else:
        oi_text = "OI giảm → Cá mập đang thoát"

    # 3. FUNDING
    if funding > 0:
        funding_text = "Funding dương → Nhiều người Long (nguy hiểm)"
    else:
        funding_text = "Funding âm → Nhiều người Short"

    # 4. PHÁT HIỆN BẪY
    if oi > 0 and funding > 0:
        bay = "⚠️ Bẫy LONG (dễ sập)"
    elif oi > 0 and funding < 0:
        bay = "⚠️ Bẫy SHORT (dễ bị kéo lên)"
    else:
        bay = "Chưa rõ bẫy"

    # 5. KẾT LUẬN
    print(f"Coin: {coin}")
    print(f"Giá: {gia}")
    print(f"Xu hướng: {xu_huong}")
    print(f"OI: {oi_text}")
    print(f"Funding: {funding_text}")
    print(f"Phát hiện: {bay}")

    # 6. GỢI Ý LỆNH
    if "Bẫy LONG" in bay:
        print("👉 Gợi ý: CANH SHORT")
    elif "Bẫy SHORT" in bay:
        print("👉 Gợi ý: CANH LONG")
    else:
        print("👉 Gợi ý: CHỜ")

    print("================================\n")


# ===== CHẠY CHƯƠNG TRÌNH =====

coin = input("Nhập coin (vd: BTCUSDT): ")
gia = float(input("Giá hiện tại: "))
oi = float(input("OI (tăng = nhập số dương, giảm = âm): "))
funding = float(input("Funding rate (vd: 0.01 hoặc -0.01): "))
volume = float(input("Volume: "))

phan_tich_coin(coin, gia, oi, funding, volume)
