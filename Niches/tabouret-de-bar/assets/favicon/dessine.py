from PIL import Image, ImageDraw
NOIR, BLANC = (23, 23, 23, 255), (255, 255, 255, 255)
S = 2048
u = S / 512


def stool(seat, legs_top, legs_bot, leg_w, rest_y, rest_w, seat_r):
    im = Image.new("RGBA", (S, S), BLANC)
    d = ImageDraw.Draw(im)
    R = lambda *v: [c * u for c in v]
    (lt, rt), (lb, rb) = legs_top, legs_bot
    # pieds en trapèzes pleins (bouts plats)
    for (xt, xb) in ((lt, lb), (rt, rb)):
        h = leg_w / 2
        d.polygon(R(xt - h, seat[3] - 10, xt + h, seat[3] - 10, xb + h, legs_bot_y, xb - h, legs_bot_y), fill=NOIR)
    # repose-pieds entre les pieds, à la hauteur rest_y
    def x_at(xt, xb, y):
        return xt + (xb - xt) * (y - (seat[3] - 10)) / (legs_bot_y - (seat[3] - 10))
    xl, xr = x_at(lt, lb, rest_y), x_at(rt, rb, rest_y)
    d.rectangle(R(xl, rest_y - rest_w / 2, xr, rest_y + rest_w / 2), fill=NOIR)
    d.rounded_rectangle(R(*seat), radius=seat_r * u, fill=NOIR)
    return im


legs_bot_y = 468
v = {
    "E-pieds-gras": stool((84, 44, 428, 124), (156, 356), (110, 402), 46, 322, 38, 30),
    "F-pieds-fins": stool((92, 52, 420, 122), (160, 352), (118, 394), 38, 318, 32, 26),
}
for n, im in v.items():
    im.resize((512, 512), Image.LANCZOS).convert("RGB").save(f"{n}-512.png")
print("ok")

legs_bot_y = 476
v2 = {
    "G-haut": stool((116, 36, 396, 110), (172, 340), (104, 408), 44, 344, 36, 28),
}
for n, im in v2.items():
    im.resize((512, 512), Image.LANCZOS).convert("RGB").save(f"{n}-512.png")
