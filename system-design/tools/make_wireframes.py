# -*- coding: utf-8 -*-
"""生成系统设计 3.2 节的界面线框图（PNG）。

三张图分别对应用户端空教室查询、用户端预约申请、管理端审批工作台。
脚本使用 Pillow 直接绘制，不依赖浏览器或前端框架；坐标以 980 逻辑像素宽
的桌面版式为准，再按 SCALE 放大输出，保证插入 Word 后文字清晰。

用法（在 system-design/ 目录）：
    python3 tools/make_wireframes.py
输出：
    diagrams/png/线框图-用户端空教室查询.png
    diagrams/png/线框图-用户端预约申请.png
    diagrams/png/线框图-管理端审批工作台.png
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "diagrams", "png")
SCALE = 2

FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_INDEX = 2  # Noto Sans CJK SC

BG = "#F3F5F8"
CARD = "#FFFFFF"
BORDER = "#DCE1E8"
GRID = "#EEF1F5"
TEXT = "#1F2937"
SUB = "#5B6573"
MUTED = "#8A94A3"
PRIMARY = "#2563EB"
PRIMARY_LIGHT = "#EAF0FE"
SUCCESS = "#0F9D6E"
SUCCESS_LIGHT = "#E7F7F0"
WARN = "#B26A06"
WARN_LIGHT = "#FDF3E1"
DANGER = "#C0392B"
DANGER_LIGHT = "#FBEAE8"
CHIP_BG = "#F1F3F6"
HEAD_BG = "#EBEEF3"

_cache = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(
            FONT_BOLD if bold else FONT_REG, int(size * SCALE),
            index=FONT_INDEX)
    return _cache[key]


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new("RGB", (int(w * SCALE), int(h * SCALE)), BG)
        self.d = ImageDraw.Draw(self.img)

    # ---------- 基础图元 ----------
    def rect(self, x, y, w, h, fill=CARD, outline=None, radius=6, width=1):
        box = [int(x * SCALE), int(y * SCALE), int((x + w) * SCALE), int((y + h) * SCALE)]
        if fill is None:
            fill = BG
        if radius:
            self.d.rounded_rectangle(box, radius=int(radius * SCALE), fill=fill,
                                     outline=outline, width=int(width * SCALE))
        else:
            self.d.rectangle(box, fill=fill, outline=outline, width=int(width * SCALE))

    def line(self, x1, y1, x2, y2, color=BORDER, width=1):
        self.d.line([int(x1 * SCALE), int(y1 * SCALE), int(x2 * SCALE), int(y2 * SCALE)],
                    fill=color, width=int(width * SCALE))

    def text(self, x, y, s, size=13, color=TEXT, bold=False, anchor="la"):
        self.d.text((x * SCALE, y * SCALE), s, font=font(size, bold), fill=color,
                    anchor=anchor)

    def length(self, s, size=13, bold=False):
        return self.d.textlength(s, font=font(size, bold)) / SCALE

    def badge(self, x, y, s, fg=PRIMARY, bg=PRIMARY_LIGHT, size=11, h=20, pad=8,
              bold=False):
        w = self.length(s, size, bold) + pad * 2
        self.rect(x, y, w, h, fill=bg, outline=None, radius=h / 2)
        self.text(x + pad, y + h / 2 + 0.5, s, size=size, color=fg, bold=bold,
                  anchor="lm")
        return w

    def chip(self, x, y, s, active=False, size=11, h=22, pad=9):
        fg = PRIMARY if active else SUB
        bg = PRIMARY_LIGHT if active else CHIP_BG
        outline = PRIMARY if active else BORDER
        w = self.length(s, size, active) + pad * 2
        self.rect(x, y, w, h, fill=bg, outline=outline, radius=h / 2)
        self.text(x + w / 2, y + h / 2 + 0.5, s, size=size, color=fg, bold=active,
                  anchor="mm")
        return w

    def field(self, x, y, w, label, value, h=30, hint=None, placeholder=False,
              size=12):
        self.text(x, y, label, size=11, color=SUB)
        self.rect(x, y + 16, w, h, fill="#FFFFFF", outline=BORDER, radius=5)
        self.text(x + 9, y + 16 + h / 2 + 0.5, value, size=size,
                  color=MUTED if placeholder else TEXT, anchor="lm")
        # 下拉箭头
        cx = x + w - 13
        cy = y + 16 + h / 2
        self.d.polygon([(cx - 4, cy - 2), (cx + 4, cy - 2), (cx, cy + 3)],
                       fill=MUTED)
        if hint:
            self.text(x, y + 16 + h + 4, hint, size=10, color=MUTED)

    def checkbox(self, x, y, checked=True, label="", size=12):
        self.rect(x, y, 13, 13, fill=PRIMARY if checked else "#FFFFFF",
                  outline=PRIMARY if checked else BORDER, radius=3)
        if checked:
            self.d.line([(x + 3) * SCALE, (y + 7) * SCALE, (x + 6) * SCALE, (y + 10) * SCALE],
                        fill="#FFFFFF", width=int(1.6 * SCALE))
            self.d.line([(x + 6) * SCALE, (y + 10) * SCALE, (x + 11) * SCALE, (y + 3) * SCALE],
                        fill="#FFFFFF", width=int(1.6 * SCALE))
        if label:
            self.text(x + 19, y + 1, label, size=size, color=TEXT)

    def btn(self, x, y, w, s, primary=True, h=30, size=12):
        self.rect(x, y, w, h, fill=PRIMARY if primary else "#FFFFFF",
                  outline=None if primary else BORDER, radius=5)
        self.text(x + w / 2, y + h / 2 + 0.5, s, size=size,
                  color="#FFFFFF" if primary else TEXT, bold=primary, anchor="mm")

    def tag(self, x, y, letter, size=10):
        r = 9
        self.d.ellipse([(x - r) * SCALE, (y - r) * SCALE, (x + r) * SCALE, (y + r) * SCALE],
                       fill=PRIMARY)
        self.text(x, y + 0.5, letter, size=size, color="#FFFFFF", bold=True,
                  anchor="mm")

    def avatar(self, x, y, r=14, color="#C9D6F5", label="陈"):
        self.d.ellipse([(x - r) * SCALE, (y - r) * SCALE, (x + r) * SCALE, (y + r) * SCALE],
                       fill=color)
        self.text(x, y + 0.5, label, size=11, color="#243A6B", bold=True, anchor="mm")

    # ---------- 通用外壳 ----------
    def browser(self, url):
        self.rect(0, 0, self.w, 30, fill="#E3E7ED", radius=0)
        for i, c in enumerate(["#E57373", "#F0B95C", "#66BB6A"]):
            self.d.ellipse([(14 + i * 15) * SCALE, 11 * SCALE,
                            (23 + i * 15) * SCALE, 20 * SCALE], fill=c)
        x = 70
        self.rect(x, 6, 420, 18, fill="#FFFFFF", outline=None, radius=9)
        self.text(x + 14, 15, url, size=10, color=SUB, anchor="lm")
        self.text(self.w - 16, 15, "统一身份认证 · 已登录", size=10, color=SUB,
                  anchor="rm")

    def app_header(self, active, admin=False, user="陈同学 · 学生"):
        self.rect(0, 30, self.w, 48, fill=CARD, radius=0)
        self.line(0, 78, self.w, 78, color=BORDER)
        self.rect(16, 39, 28, 28, fill=PRIMARY, radius=7)
        self.text(30, 53, "空", size=14, color="#FFFFFF", bold=True, anchor="mm")
        self.text(52, 53, "校园空教室预约" + (" · 管理端" if admin else ""),
                  size=14, color=TEXT, bold=True, anchor="lm")
        items = (["审批工作台", "教室管理", "违约与信用", "统计报表", "用户与权限"]
                 if admin else ["空教室查询", "我的预约", "消息", "信用中心"])
        x = 250
        for it in items:
            is_active = it == active
            self.text(x, 53, it, size=12, color=PRIMARY if is_active else SUB,
                      bold=is_active, anchor="lm")
            if is_active:
                self.line(x - 2, 73, x + self.length(it, 12, True) + 2, 73,
                          color=PRIMARY, width=2)
            x += self.length(it, 12, True) + 24
        self.avatar(self.w - 120, 53, 12, label=user[0])
        self.text(self.w - 102, 53, user, size=11, color=SUB, anchor="lm")

    def legend(self, items, y):
        self.line(0, y - 8, self.w, y - 8, color=BORDER)
        x = 16
        for letter, label in items:
            self.tag(x + 8, y + 8, letter, size=9)
            self.text(x + 22, y + 8, label, size=10, color=SUB, anchor="lm")
            x += 22 + self.length(label, 10) + 22

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        path = os.path.join(OUT, name)
        self.img.save(path, "PNG", optimize=True)
        print("written:", path, self.img.size)


# ============================================================
# 图 3-3 用户端 · 空教室查询
# ============================================================
def screen_query():
    W, H = 980, 634
    c = Canvas(W, H)
    c.browser("https://cfrms.fzu.edu.cn/classrooms/available")
    c.app_header("空教室查询")

    top = 92
    # 左：筛选条件
    c.rect(16, top, 232, 468)
    c.text(30, top + 16, "筛选条件", size=14, bold=True)
    y = top + 46
    c.field(30, y, 204, "日期", "2026-11-20（周五）")
    c.text(30, y + 60, "时间段", size=11, color=SUB)
    c.rect(30, y + 76, 96, 30, fill="#FFFFFF", outline=BORDER, radius=5)
    c.text(38, y + 91, "14:00", size=12, anchor="lm")
    c.text(136, y + 91, "—", size=12, color=MUTED, anchor="mm")
    c.rect(142, y + 76, 92, 30, fill="#FFFFFF", outline=BORDER, radius=5)
    c.text(150, y + 91, "16:00", size=12, anchor="lm")
    c.text(30, y + 116, "单次时长 ≤ 4 小时，最远可约 14 天", size=10, color=MUTED)
    y2 = y + 142
    c.field(30, y2, 204, "楼栋", "全部楼栋")
    y3 = y2 + 60
    c.field(30, y3, 204, "容量下限", "≥ 40 人")
    y4 = y3 + 60
    c.text(30, y4, "教室类型", size=11, color=SUB)
    c.chip(30, y4 + 18, "普通", size=10)
    c.chip(66, y4 + 18, "多媒体", active=True, size=10)
    c.chip(112, y4 + 18, "机房", size=10)
    c.chip(148, y4 + 18, "研讨", size=10)
    y5 = y4 + 54
    c.field(30, y5, 204, "所需设备", "投影 · 白板")
    c.checkbox(30, y5 + 60, checked=False, label="只看免审批教室")
    c.btn(30, y5 + 88, 204, "查询空教室", h=32)
    c.tag(24, top - 6, "A")

    # 中：结果列表
    mx, mw = 262, 468
    c.text(mx, top + 2, "空教室 · 2026-11-20 14:00–16:00", size=15, bold=True)
    c.badge(mx + 246, top, "12 间可约", fg=SUCCESS, bg=SUCCESS_LIGHT, size=10)
    c.text(mx + mw - 4, top + 8, "排序：容量 ↓", size=11, color=SUB, anchor="ra")

    c.rect(mx, top + 30, mw, 34, fill="#F7F9FC", outline=BORDER, radius=5)
    c.d.ellipse([(mx + 10) * SCALE, (top + 43) * SCALE,
                 (mx + 18) * SCALE, (top + 51) * SCALE], fill=SUCCESS)
    c.text(mx + 25, top + 47, "课表数据同步于今日 12:30，数据完整", size=10,
           color=SUB, anchor="lm")

    ty = top + 74
    cols = [("教室", 0), ("容量", 96), ("类型", 140), ("设备", 196), ("审批", 276),
            ("可连续预约", 330), ("操作", 398)]
    c.rect(mx, ty, mw, 30, fill="#F1F4F8", radius=4)
    for name, dx in cols:
        c.text(mx + 10 + dx, ty + 15, name, size=10, color=SUB, bold=True,
               anchor="lm")
    rows = [
        ("A-201", "教学楼A", "60", "多媒体", "投影/白板", "免审批", "2 小时", True),
        ("A-305", "教学楼A", "45", "普通", "白板", "需审批", "1.5 小时", False),
        ("B-210", "教学楼B", "80", "多媒体", "投影", "免审批", "2 小时", False),
        ("B-306", "教学楼B", "30", "研讨", "显示屏", "需审批", "1 小时", False),
        ("C-102", "实验楼C", "50", "机房", "电脑", "免审批", "2 小时", False),
    ]
    ry = ty + 30
    for i, (room, bld, cap, typ, dev, appr, dur, sel) in enumerate(rows):
        rh = 42
        if sel:
            c.rect(mx, ry, mw, rh, fill=PRIMARY_LIGHT, outline=None, radius=0)
            c.rect(mx, ry, 3, rh, fill=PRIMARY, radius=0)
        else:
            c.line(mx, ry + rh, mx + mw, ry + rh, color=GRID)
        c.text(mx + 11, ry + rh / 2, room, size=11, bold=True, anchor="lm")
        c.text(mx + 11, ry + rh / 2 + 12, bld, size=9, color=MUTED, anchor="lm")
        c.text(mx + 96 + 10, ry + rh / 2, cap, size=10, color=SUB, anchor="lm")
        c.text(mx + 140 + 10, ry + rh / 2, typ, size=10, color=SUB, anchor="lm")
        c.text(mx + 196 + 10, ry + rh / 2, dev, size=10, color=SUB, anchor="lm")
        c.badge(mx + 276 + 10, ry + rh / 2 - 9,
                appr, fg=WARN if appr == "需审批" else SUCCESS,
                bg=WARN_LIGHT if appr == "需审批" else SUCCESS_LIGHT,
                size=9, h=18, pad=6)
        c.text(mx + 330 + 10, ry + rh / 2, dur, size=10, color=SUB, anchor="lm")
        c.btn(mx + 398 + 4, ry + 8, 56, "去预约", primary=sel, h=26, size=10)
        ry += rh
    c.text(mx + mw - 4, ry + 14, "1  2  3 …  下一页", size=10, color=SUB, anchor="ra")
    c.tag(mx - 6, top + 10, "B")

    # 右：时段明细
    rx, rw = 746, 218
    c.rect(rx, top, rw, 468)
    c.text(rx + 14, top + 16, "已选教室", size=11, color=SUB)
    c.text(rx + 14, top + 36, "A-201", size=18, bold=True)
    c.text(rx + 84, top + 42, "教学楼A · 60 人 · 多媒体", size=10, color=SUB)
    c.badge(rx + 14, top + 62, "免审批", fg=SUCCESS, bg=SUCCESS_LIGHT, size=10)
    c.badge(rx + 76, top + 62, "2h 连续", fg=PRIMARY, bg=PRIMARY_LIGHT, size=10)
    c.line(rx + 14, top + 96, rx + rw - 14, top + 96, color=GRID)
    c.text(rx + 14, top + 108, "当日时段", size=11, color=SUB, bold=True)
    slots = [("08:00", "09:50", "free"), ("10:00", "11:50", "course"),
             ("12:00", "13:50", "free"), ("14:00", "16:00", "selected"),
             ("16:00", "17:50", "free"), ("18:00", "19:50", "course"),
             ("20:00", "21:50", "free")]
    sy = top + 130
    for a, b, state in slots:
        color = {"free": SUCCESS_LIGHT, "course": "#EDEFF2", "selected": PRIMARY_LIGHT}[state]
        edge = {"free": SUCCESS, "course": BORDER, "selected": PRIMARY}[state]
        c.rect(rx + 14, sy, rw - 28, 24, fill=color, outline=None, radius=4)
        c.text(rx + 22, sy + 12, a + "–" + b, size=10,
               color=PRIMARY if state == "selected" else SUB, anchor="lm")
        label = {"free": "可约", "course": "课表", "selected": "已选"}[state]
        c.text(rx + rw - 22, sy + 12, label, size=9,
               color=PRIMARY if state == "selected" else MUTED, anchor="rm")
        sy += 28
    c.text(rx + 14, top + 338, "该时段连续空闲 2 小时，满足所选时长", size=10,
           color=SUB)
    c.btn(rx + 14, top + 366, rw - 28, "去预约", h=34, size=13)
    c.text(rx + 14, top + 410, "查看该教室未来 14 天 →", size=10, color=PRIMARY)
    c.text(rx + 14, top + 430, "距开始不足 30 分钟不可预约", size=9, color=MUTED)
    c.tag(rx + rw + 4, top - 6, "C")

    c.legend([("A", "查询筛选"), ("B", "空教室结果列表"), ("C", "教室时段明细与预约入口")],
             H - 32)
    c.save("线框图-用户端空教室查询.png")


# ============================================================
# 图 3-4 用户端 · 预约申请
# ============================================================
def screen_reserve():
    W, H = 980, 700
    c = Canvas(W, H)
    c.browser("https://cfrms.fzu.edu.cn/reservations/new")
    c.app_header("空教室查询")

    c.text(16, 92, "提交预约申请", size=17, bold=True)
    c.text(16, 118, "A-201 · 教学楼A · 2026-11-20 14:00–16:00", size=11, color=SUB)

    # 步骤条
    sx, sy = 16, 140
    steps = [("1", "选择教室与时段", "done"), ("2", "填写预约信息", "active"),
             ("3", "确认并提交", "todo")]
    x = sx
    for i, (num, label, state) in enumerate(steps):
        col = SUCCESS if state == "done" else (PRIMARY if state == "active" else MUTED)
        bg = SUCCESS if state == "done" else (PRIMARY if state == "active" else "#E5E8ED")
        c.d.ellipse([x * SCALE, sy * SCALE, (x + 22) * SCALE, (sy + 22) * SCALE], fill=bg)
        c.text(x + 11, sy + 11.5, "✓" if state == "done" else num, size=10,
               color="#FFFFFF", bold=True, anchor="mm")
        c.text(x + 30, sy + 11, label, size=11, color=col,
               bold=(state == "active"), anchor="lm")
        x += 30 + c.length(label, 11, True) + 30
        if i < 2:
            c.line(x - 26, sy + 11, x - 4, sy + 11, color="#E1E5EB", width=2)
    c.tag(10, 136, "A")

    top = 178
    # 左：预约信息表单
    fx, fw = 16, 612
    c.rect(fx, top, fw, 432)
    c.text(fx + 18, top + 16, "预约信息", size=14, bold=True)
    c.text(fx + fw - 18, top + 18, "带 * 为必填", size=10, color=MUTED, anchor="ra")
    c.line(fx + 18, top + 40, fx + fw - 18, top + 40, color=GRID)

    # 资源摘要
    c.rect(fx + 18, top + 52, fw - 36, 52, fill="#F8FAFD", outline=BORDER, radius=6)
    c.text(fx + 30, top + 66, "教室", size=9, color=MUTED)
    c.text(fx + 30, top + 82, "A-201 · 教学楼A · 60 人", size=12, bold=True)
    c.text(fx + 236, top + 66, "时段", size=9, color=MUTED)
    c.text(fx + 236, top + 82, "11-20 14:00–16:00 · 2 小时", size=12, bold=True)
    c.text(fx + fw - 30, top + 78, "更换资源", size=10, color=PRIMARY, anchor="ra")

    # 用途类别
    c.text(fx + 18, top + 120, "用途类别 *", size=11, color=SUB)
    uses = ["自习", "小组讨论", "补课", "答疑", "会议", "社团活动"]
    ux = fx + 18
    for u in uses:
        w = c.chip(ux, top + 138, u, active=(u == "社团活动"), size=10, h=22)
        ux += w + 7
    c.badge(fx + 18, top + 166, "需审批 · 需上传活动审批材料", fg=WARN, bg=WARN_LIGHT,
            size=9, h=18)
    c.tag(fx + fw - 8, top + 128, "C")

    # 字段
    c.text(fx + 18, top + 196, "使用人数 *", size=11, color=SUB)
    c.rect(fx + 18, top + 212, 118, 30, fill="#FFFFFF", outline=BORDER, radius=5)
    c.text(fx + 28, top + 227.5, "40", size=12, anchor="lm")
    c.text(fx + 54, top + 227.5, "人", size=10, color=MUTED, anchor="lm")
    c.text(fx + 146, top + 227.5, "容量 60 人，符合要求", size=10, color=SUCCESS,
           anchor="lm")
    c.text(fx + 268, top + 196, "联系电话 *", size=11, color=SUB)
    c.rect(fx + 268, top + 212, 150, 30, fill="#FFFFFF", outline=BORDER, radius=5)
    c.text(fx + 278, top + 227.5, "138 0013 8000", size=12, anchor="lm")
    c.text(fx + 428, top + 227.5, "仅管理员可见", size=10, color=MUTED, anchor="lm")

    c.text(fx + 18, top + 258, "备注", size=11, color=SUB)
    c.rect(fx + 18, top + 274, fw - 36, 46, fill="#FFFFFF", outline=BORDER, radius=5)
    c.text(fx + 28, top + 284, "社团读书分享会，需要投影与白板，预计 40 人。", size=11,
           color=SUB)
    c.text(fx + fw - 28, top + 306, "24 / 200", size=9, color=MUTED, anchor="ra")

    # 材料上传
    c.text(fx + 18, top + 332, "证明材料 *", size=11, color=SUB)
    c.rect(fx + 18, top + 348, fw - 36, 58, fill="#FCFDFF", outline=BORDER, radius=6)
    c.d.rounded_rectangle([(fx + 18) * SCALE, (top + 348) * SCALE,
                           (fx + fw - 18) * SCALE, (top + 406) * SCALE],
                          radius=6 * SCALE, outline="#B9C3D2", width=SCALE)
    c.text(fx + 32, top + 362, "上传活动审批材料（PDF / JPG，≤ 10 MB）", size=10, color=SUB)
    c.rect(fx + 32, top + 380, 176, 20, fill=SUCCESS_LIGHT, outline=None, radius=10)
    c.text(fx + 40, top + 390, "✓ 读书分享会审批表.pdf · 1.2 MB", size=9,
           color=SUCCESS, anchor="lm")
    c.text(fx + fw - 30, top + 390, "重新上传", size=10, color=PRIMARY, anchor="rm")

    c.checkbox(fx + 18, top + 416, checked=True, label="我已阅读并同意《教室使用承诺》", size=10)
    c.tag(fx + fw - 8, top + 340, "D")

    # 右：摘要与自检
    rx, rw = 644, 320
    c.rect(rx, top, rw, 432)
    c.text(rx + 16, top + 16, "预约摘要", size=14, bold=True)
    c.badge(rx + 16, top + 42, "提交后：待审批", fg=WARN, bg=WARN_LIGHT, size=10, h=20)
    c.text(rx + 132, top + 52, "社团活动属需审批类", size=9, color=MUTED, anchor="lm")
    c.line(rx + 16, top + 74, rx + rw - 16, top + 74, color=GRID)

    pairs = [("教室", "A-201 · 教学楼A"), ("时段", "11-20 14:00–16:00"),
             ("用途", "社团活动"), ("人数", "40 / 60 人"),
             ("提前量", "5 小时 20 分（≥ 4 小时）")]
    py = top + 86
    for k, v in pairs:
        c.text(rx + 16, py, k, size=10, color=MUTED)
        c.text(rx + rw - 16, py, v, size=10, color=TEXT, anchor="ra")
        py += 24

    c.line(rx + 16, top + 216, rx + rw - 16, top + 216, color=GRID)
    c.text(rx + 16, top + 228, "提交前自检", size=11, bold=True)
    checks = ["时间在可预约的 1–14 天内", "单次时长 ≤ 4 小时", "人数未超过教室容量",
              "在途预约 1 / 3，未超上限", "证明材料已上传"]
    cy = top + 250
    for s in checks:
        c.d.ellipse([(rx + 16) * SCALE, (cy + 2) * SCALE,
                     (rx + 26) * SCALE, (cy + 12) * SCALE], fill=SUCCESS_LIGHT)
        c.text(rx + 21, cy + 7.5, "✓", size=8, color=SUCCESS, anchor="mm")
        c.text(rx + 32, cy + 7, s, size=10, color=SUB)
        cy += 22
    c.rect(rx + 16, top + 364, rw - 32, 34, fill="#F8FAFD", outline=BORDER, radius=5)
    c.text(rx + 26, top + 374, "提交即占用该时段；审批 24 小时内处理，", size=9, color=SUB)
    c.text(rx + 26, top + 386, "通过后可签到。", size=9, color=SUB)
    c.tag(rx + rw + 4, top + 10, "B")

    # 底部操作条
    c.rect(0, H - 80, W, 44, fill=CARD, radius=0)
    c.line(0, H - 80, W, H - 80, color=BORDER)
    c.btn(16, H - 71, 92, "← 上一步", primary=False, h=30)
    c.btn(W - 168, H - 72, 152, "提交申请", h=32, size=13)
    c.text(W - 182, H - 56, "提交后不可直接修改，可在“我的预约”中变更", size=9,
           color=MUTED, anchor="ra")

    c.legend([("A", "流程步骤"), ("B", "规则自检与状态预判"), ("C", "用途与审批联动"),
              ("D", "证明材料上传")], H - 22)
    c.save("线框图-用户端预约申请.png")


# ============================================================
# 图 3-5 管理端 · 审批工作台
# ============================================================
def screen_approval():
    W, H = 980, 650
    c = Canvas(W, H)
    c.browser("https://cfrms.fzu.edu.cn/admin/approvals")
    c.app_header("审批工作台", admin=True, user="李老师 · 教室管理员")

    top = 92
    c.text(16, top, "审批工作台", size=17, bold=True)
    c.badge(120, top + 2, "待审批 8", fg=WARN, bg=WARN_LIGHT, size=10)
    c.text(W - 16, top + 8, "自动刷新 30s · 上次 12:31", size=10, color=MUTED,
           anchor="ra")

    # 左：待办列表
    lx, lw = 16, 428
    c.rect(lx, top + 34, lw, 486)
    c.text(lx + 14, top + 48, "待办列表", size=13, bold=True)
    fl = ["楼栋 全部", "日期 今天", "用途 全部", "身份 全部"]
    fx = lx + 14
    for f in fl:
        w = c.chip(fx, top + 70, f, size=9, h=20, pad=7)
        fx += w + 6
    c.rect(lx + 14, top + 100, lw - 28, 26, fill=WARN_LIGHT, outline=None, radius=4)
    c.text(lx + 24, top + 113, "⚠ 2 条申请在 A-201 14:00–16:00 冲突，已聚合", size=9,
           color=WARN, anchor="lm")
    c.tag(lx + lw - 8, top + 42, "A")

    items = [
        ("郭同学 · 学生", "A-201 · 14:00–16:00", "社团活动 · 40 人", "09:12", "冲突", True),
        ("王老师 · 教师", "A-201 · 14:00–16:00", "补课 · 45 人", "09:26", "冲突", False),
        ("刘同学 · 学生", "B-210 · 16:00–18:00", "小组讨论 · 6 人", "10:02", "", False),
        ("赵老师 · 教师", "C-102 · 19:00–21:00", "答疑 · 20 人", "10:35", "", False),
    ]
    iy = top + 136
    for name, room, use, tm, conflict, sel in items:
        hh = 82
        if sel:
            c.rect(lx + 14, iy, lw - 28, hh - 8, fill=PRIMARY_LIGHT, outline=None, radius=5)
            c.rect(lx + 14, iy, 3, hh - 8, fill=PRIMARY, radius=0)
        c.text(lx + 26, iy + 10, name, size=11, bold=sel)
        c.text(lx + lw - 28, iy + 11, tm, size=9, color=MUTED, anchor="ra")
        c.text(lx + 26, iy + 28, room, size=10, color=SUB)
        c.text(lx + 26, iy + 44, use, size=10, color=SUB)
        c.badge(lx + 26, iy + 55, "待审批", fg=WARN, bg=WARN_LIGHT, size=9, h=17, pad=5)
        if conflict:
            c.badge(lx + 80, iy + 55, "时段冲突", fg=DANGER, bg=DANGER_LIGHT, size=9,
                    h=17, pad=5)
        if not sel:
            c.line(lx + 14, iy + hh - 8, lx + lw - 14, iy + hh - 8, color=GRID)
        iy += hh
    c.text(lx + lw - 14, iy + 6, "加载更多待办 →", size=10, color=PRIMARY, anchor="ra")
    c.tag(lx + lw - 8, top + 130, "B")

    # 右：申请详情
    rx, rw = 456, 508
    c.rect(rx, top + 34, rw, 486)
    c.text(rx + 16, top + 48, "申请 R-20261120-013", size=13, bold=True)
    c.badge(rx + 186, top + 50, "待审批", fg=WARN, bg=WARN_LIGHT, size=9, h=18)
    c.text(rx + rw - 16, top + 51, "提交于 11-20 09:12", size=9, color=MUTED, anchor="ra")
    c.line(rx + 16, top + 72, rx + rw - 16, top + 72, color=GRID)

    c.avatar(rx + 28, top + 88, 12, label="郭")
    c.text(rx + 46, top + 82, "郭同学 · 学生 · 计算机学院", size=11, bold=True)
    c.text(rx + 46, top + 96, "信用正常 · 历史违约 1 次 · 在途预约 1 条", size=9,
           color=SUB)
    c.badge(rx + rw - 88, top + 82, "信用正常", fg=SUCCESS, bg=SUCCESS_LIGHT, size=9,
            h=18)

    # 详情网格
    gy = top + 116
    cells = [("教室", "A-201 · 教学楼A · 60 人"), ("时段", "11-20 14:00–16:00 · 2h"),
             ("用途", "社团活动（需审批）"), ("人数 / 电话", "40 人 / 138****8000"),
             ("材料", "读书分享会审批表.pdf 查看"), ("课表校验", "该时段无课程占用 ✓")]
    for i, (k, v) in enumerate(cells):
        col, row = i % 2, i // 2
        cx = rx + 16 + col * 244
        cy = gy + row * 34
        c.text(cx, cy, k, size=9, color=MUTED)
        c.text(cx + 52, cy, v, size=10, color=TEXT)

    # 冲突提示
    c.rect(rx + 16, top + 224, rw - 32, 34, fill=WARN_LIGHT, outline=None, radius=5)
    c.text(rx + 26, top + 234, "冲突提示：同教室同时段另有 1 条待审批申请（王老师 · 补课），", size=9, color=WARN)
    c.text(rx + 26, top + 246, "通过本申请后，另一条将无法通过，请先与申请人确认。", size=9, color=WARN)
    c.tag(rx + rw - 8, top + 116, "C")

    # 审批决定
    c.text(rx + 16, top + 274, "审批决定", size=11, bold=True)
    c.btn(rx + 16, top + 294, 84, "通过", h=30, size=11)
    c.btn(rx + 108, top + 294, 118, "调整资源后通过", primary=False, h=30, size=10)
    c.btn(rx + 234, top + 294, 92, "退回补充", primary=False, h=30, size=10)
    c.btn(rx + 334, top + 294, 76, "驳回", primary=False, h=30, size=10)
    c.rect(rx + 16, top + 334, rw - 32, 40, fill="#FFFFFF", outline=BORDER, radius=5)
    c.text(rx + 26, top + 344, "驳回 / 退回说明（驳回必填）", size=9, color=MUTED)
    c.text(rx + 26, top + 358, "例如：活动审批材料缺少学院盖章，请补充后重新提交。", size=9, color=MUTED)
    c.tag(rx + rw - 8, top + 288, "D")

    # 审批日志
    c.line(rx + 16, top + 388, rx + rw - 16, top + 388, color=GRID)
    c.text(rx + 16, top + 398, "审批日志", size=11, bold=True)
    logs = [("09:12", "申请人提交，系统校验通过"), ("09:13", "待办通知已推送（站内信 / 短信）"),
            ("11:45", "管理员打开申请详情")]
    ly = top + 418
    for t, s in logs:
        c.d.ellipse([(rx + 18) * SCALE, (ly + 3) * SCALE, (rx + 26) * SCALE,
                     (ly + 11) * SCALE], fill=PRIMARY_LIGHT)
        c.text(rx + 34, ly, t, size=9, color=MUTED)
        c.text(rx + 70, ly, s, size=9, color=SUB)
        ly += 20
    c.text(rx + 16, top + 480, "审批结论、理由与是否调整资源将写入审批日志，操作不可删除。", size=8,
           color=MUTED)

    c.legend([("A", "冲突聚合与筛选"), ("B", "待办列表"), ("C", "申请详情与冲突提示"),
              ("D", "审批决定与日志")], H - 28)
    c.save("线框图-管理端审批工作台.png")


# ============================================================
# 图 3-2 界面导航结构（按角色的页面层级）
# ============================================================
def screen_navigation():
    W, H = 880, 620
    c = Canvas(W, H)

    columns = [
        dict(x=16, w=400, title="用户端 UI_USER", sub="学生 / 教师",
             fill="#F3FAF6", line="#9CC9B2", nodes=[
                 ("空教室查询（首页）", 0),
                 ("教室时段明细（右侧面板）", 1),
                 ("预约申请（3 个步骤）", 1),
                 ("提交结果（成功 / 待审批 / 不通过）", 2),
                 ("我的预约", 0),
                 ("预约详情（签到 / 取消 / 变更）", 1),
                 ("签到页（扫码直达）", 2),
                 ("消息中心", 0),
                 ("信用中心（限制期提示）", 0),
             ]),
        dict(x=424, w=280, title="管理端 UI_ADMIN", sub="教室 / 系统 / 教务管理员",
             fill="#FFF9EE", line="#E4C58B", nodes=[
                 ("审批工作台", 0),
                 ("申请详情与决策", 1),
                 ("教室管理", 0),
                 ("违约与信用管理", 0),
                 ("统计报表", 0),
                 ("用户与权限", 0),
             ]),
        dict(x=712, w=152, title="任务入口 UI_ENTRY", sub="无界面 · 调度触发",
             fill="#F4F6F8", line="#C6CBD2", nodes=[
                 ("超时未签到释放", 0),
                 ("教务课表同步", 0),
                 ("报表异步导出", 0),
             ]),
    ]

    # 根节点
    c.rect(280, 14, 320, 38, fill=CARD, outline=PRIMARY, radius=8, width=1.4)
    c.text(440, 33.5, "登录页 · 统一身份认证（SSO）", size=13.5, bold=True,
           anchor="mm")
    # 根到三列
    c.line(440, 52, 440, 66, color=SUB, width=1.2)
    for col in columns:
        cx = col["x"] + col["w"] / 2
        c.line(440, 66, cx, 66, color=SUB, width=1.2)
        c.line(cx, 66, cx, 82, color=SUB, width=1.2)

    for col in columns:
        x, w = col["x"], col["w"]
        c.rect(x, 82, w, 466, fill=col["fill"], outline=col["line"], radius=8)
        c.rect(x, 82, w, 46, fill="#FFFFFF", outline=None, radius=8)
        c.rect(x, 118, w, 10, fill=col["fill"], outline=None, radius=0)
        c.line(x, 128, x + w, 128, color=col["line"])
        c.text(x + 12, 97, col["title"], size=12.5, bold=True)
        c.text(x + 12, 114, col["sub"], size=9.5, color=SUB)

        nodes = col["nodes"]
        ys, y = [], 146
        boxes = []
        for label, level in nodes:
            h = 30
            bx = x + 12 + level * 26
            bw = w - 24 - level * 26
            ys.append(y)
            boxes.append((bx, y, bw, h, level))
            y += h + 9

        # 父节点到子节点的连接线
        for i, (label, level) in enumerate(nodes):
            if level == 0:
                continue
            # 找最近的上一级父节点
            parent = None
            for j in range(i - 1, -1, -1):
                if nodes[j][1] == level - 1:
                    parent = j
                    break
            if parent is None:
                continue
            px, py, pw, ph, _ = boxes[parent]
            rail = px + 14
            children = [boxes[k] for k in range(i, len(nodes))
                        if nodes[k][1] == level and
                        all(nodes[m][1] < level or m < k
                            for m in range(i, k))]
            last = children[-1] if children else boxes[i]
            c.line(rail, py + ph, rail, last[1] + last[3] / 2, color="#B9C0C9",
                   width=1.1)
            for (cx0, cy0, cw0, ch0, _) in children:
                c.line(rail, cy0 + ch0 / 2, cx0, cy0 + ch0 / 2,
                       color="#B9C0C9", width=1.1)

        for (bx, by, bw, bh, level), (label, _) in zip(boxes, nodes):
            fill = "#FFFFFF" if level == 0 else "#FBFCFE"
            edge = "#AFB8C4" if level == 0 else "#CED4DC"
            c.rect(bx, by, bw, bh, fill=fill, outline=edge, radius=5, width=1)
            c.rect(bx, by, 3, bh, fill=PRIMARY if level == 0 else "#9DB4E8",
                   outline=None, radius=2)
            c.text(bx + 11, by + bh / 2 + 0.5, label, size=11 if level > 0 else 11.5,
                   color=TEXT if level < 2 else SUB,
                   bold=(level == 0), anchor="lm")

    c.text(16, 570, "实线：页面层级与常规跳转。扫码、消息通知可跨层直达签到页与预约详情；"
                    "页面层级不超过 3 级。", size=10, color=SUB)
    c.text(16, 590, "顶部导航：用户端为“空教室查询 / 我的预约 / 消息 / 信用中心”；"
                    "管理端按角色显示“审批工作台 / 教室管理 / 违约与信用 / 统计报表 / 用户与权限”。",
           size=9.5, color=MUTED)
    c.save("导航图-界面结构.png")


if __name__ == "__main__":
    screen_navigation()
    screen_query()
    screen_reserve()
    screen_approval()
