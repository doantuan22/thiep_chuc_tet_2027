# Đóng gói các bản thu pháo hoa thật (CC0, Freesound / FSD50K) vào window.PHAO (không cần ffmpeg).
# Trình duyệt tự giải mã trong TIENG (giaiPhao) rồi tách từng tiếng nổ và tiếng lách tách thật,
# ghép thêm âm trầm, tiếng rít nổ và độ vang bầu trời hai kênh.
# Chạy: python phao-xa.py [thư mục chứa firework-2/3/4.mp3] [--ghi ../../index.html]
import base64, os, re, sys

goc = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phao-goc')
ghi = None
args = sys.argv[1:]
for i, a in enumerate(args):
    if a == '--ghi' and i + 1 < len(args):
        ghi = args[i + 1]
    elif not a.startswith('-') and (i == 0 or args[i - 1] != '--ghi'):
        goc = a

muc = [('goc2', 'firework-2.mp3'), ('goc3', 'firework-3.mp3'), ('goc4', 'firework-4.mp3')]
dong = []
for khoa, tep in muc:
    duong = os.path.join(goc, tep)
    with open(duong, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('ascii')
    dong.append(f"  {khoa}: '{b64}'")

khoi = "/* Tiếng pháo hoa thật CC0 (firework-2,3,4.mp3), giải mã & xử lý tại trình duyệt, xem ma-dung/ma-dung-am-thanh/phao-xa.py */\nwindow.PHAO = {\n" + ",\n".join(dong) + "\n};"

if ghi:
    with open(ghi, 'r', encoding='utf-8') as f:
        html = f.read()
    moi, dem = re.subn(
        r"/\* Tiếng pháo hoa[^*]*\*/\s*window\.PHAO = \{[\s\S]*?\};",
        khoi,
        html,
        count=1,
    )
    if dem != 1:
        raise SystemExit(f"Không tìm thấy khối window.PHAO duy nhất trong {ghi} (khớp {dem})")
    with open(ghi, 'w', encoding='utf-8', newline='\n') as f:
        f.write(moi)
    print(f"Đã cập nhật window.PHAO trong {ghi} ({len(khoi)} ký tự)")
else:
    print(khoi)
