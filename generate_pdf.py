"""
PulseBoard — Excalidraw Design System Showcase (20 pages)
Hand-drawn aesthetic with clean modern styling via ReportLab
"""
import math
import random
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white, black, Color
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

W, H = letter  # 612 x 792

# Brand colors
BLUE = HexColor("#3b82f6")
BLUE_DARK = HexColor("#1e40af")
BLUE_LIGHT = HexColor("#dbeafe")
GREEN = HexColor("#10b981")
GREEN_LIGHT = HexColor("#d1fae5")
AMBER = HexColor("#f59e0b")
AMBER_LIGHT = HexColor("#fef3c7")
RED = HexColor("#ef4444")
RED_LIGHT = HexColor("#fee2e2")
SLATE = HexColor("#64748b")
SLATE_LIGHT = HexColor("#f1f5f9")
SLATE_DARK = HexColor("#1e293b")
PURPLE = HexColor("#8b5cf6")
PURPLE_LIGHT = HexColor("#ede9fe")
BG = HexColor("#ffffff")
WARM_BG = HexColor("#f8f7f4")

def seed_random(page_num):
    random.seed(42 + page_num)

def sketchy_line(c, x1, y1, x2, y2, jitter=1.5):
    """Draw a slightly wobbly hand-drawn line"""
    c.saveState()
    p = c.beginPath()
    p.moveTo(x1 + random.uniform(-jitter, jitter), y1 + random.uniform(-jitter, jitter))
    # Add slight curve
    mx = (x1 + x2) / 2 + random.uniform(-jitter*2, jitter*2)
    my = (y1 + y2) / 2 + random.uniform(-jitter*2, jitter*2)
    p.lineTo(mx, my)
    p.lineTo(x2 + random.uniform(-jitter, jitter), y2 + random.uniform(-jitter, jitter))
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

def sketchy_rect(c, x, y, w, h, fill_color=None, stroke_color=SLATE_DARK, stroke_width=1.5, radius=0):
    """Draw a hand-drawn rectangle"""
    c.saveState()
    j = 1.2
    if fill_color:
        c.setFillColor(fill_color)
        c.setStrokeColor(fill_color)
        if radius > 0:
            c.roundRect(x, y, w, h, radius, fill=1, stroke=0)
        else:
            c.rect(x, y, w, h, fill=1, stroke=0)
    c.setStrokeColor(stroke_color)
    c.setLineWidth(stroke_width)
    # Top
    sketchy_line(c, x, y+h, x+w, y+h, j)
    # Right
    sketchy_line(c, x+w, y+h, x+w, y, j)
    # Bottom
    sketchy_line(c, x+w, y, x, y, j)
    # Left
    sketchy_line(c, x, y, x, y+h, j)
    c.restoreState()

def sketchy_rounded_rect(c, x, y, w, h, fill_color=None, stroke_color=SLATE_DARK, stroke_width=1.5):
    """Rounded rect with hand-drawn border overlay"""
    c.saveState()
    r = 8
    if fill_color:
        c.setFillColor(fill_color)
        c.setStrokeColor(stroke_color)
        c.setLineWidth(stroke_width)
        c.roundRect(x, y, w, h, r, fill=1, stroke=1)
    else:
        c.setStrokeColor(stroke_color)
        c.setLineWidth(stroke_width)
        c.roundRect(x, y, w, h, r, fill=0, stroke=1)
    c.restoreState()

def sketchy_ellipse(c, cx, cy, rx, ry, fill_color=None, stroke_color=SLATE_DARK, stroke_width=1.5):
    """Hand-drawn ellipse"""
    c.saveState()
    if fill_color:
        c.setFillColor(fill_color)
    c.setStrokeColor(stroke_color)
    c.setLineWidth(stroke_width)
    c.ellipse(cx-rx, cy-ry, cx+rx, cy+ry, fill=1 if fill_color else 0, stroke=1)
    c.restoreState()

def sketchy_diamond(c, cx, cy, size, fill_color=None, stroke_color=SLATE_DARK):
    """Hand-drawn diamond"""
    c.saveState()
    if fill_color:
        c.setFillColor(fill_color)
    c.setStrokeColor(stroke_color)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(cx, cy + size)
    p.lineTo(cx + size, cy)
    p.lineTo(cx, cy - size)
    p.lineTo(cx - size, cy)
    p.close()
    c.drawPath(p, fill=1 if fill_color else 0, stroke=1)
    c.restoreState()

def arrow(c, x1, y1, x2, y2, color=SLATE_DARK, width=1.5):
    """Draw arrow with arrowhead"""
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(width)
    sketchy_line(c, x1, y1, x2, y2, 0.8)
    # Arrowhead
    angle = math.atan2(y2 - y1, x2 - x1)
    sz = 8
    ax1 = x2 - sz * math.cos(angle - 0.4)
    ay1 = y2 - sz * math.sin(angle - 0.4)
    ax2 = x2 - sz * math.cos(angle + 0.4)
    ay2 = y2 - sz * math.sin(angle + 0.4)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(ax1, ay1)
    p.lineTo(ax2, ay2)
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    c.restoreState()

def text(c, x, y, txt, size=11, color=SLATE_DARK, font="Helvetica", align="left"):
    c.saveState()
    c.setFillColor(color)
    c.setFont(font, size)
    if align == "center":
        tw = c.stringWidth(txt, font, size)
        c.drawString(x - tw/2, y, txt)
    elif align == "right":
        tw = c.stringWidth(txt, font, size)
        c.drawString(x - tw, y, txt)
    else:
        c.drawString(x, y, txt)
    c.restoreState()

def page_header(c, title, subtitle="", page_num=1):
    """Draw page header with title and page number"""
    # Light top bar
    c.setFillColor(SLATE_LIGHT)
    c.rect(0, H - 60, W, 60, fill=1, stroke=0)
    # Title
    text(c, 40, H - 40, title, 16, BLUE_DARK, "Helvetica-Bold")
    if subtitle:
        text(c, 40, H - 55, subtitle, 10, SLATE)
    # Page num
    text(c, W - 40, H - 40, f"{page_num}", 12, SLATE, align="right")
    # PulseBoard badge
    text(c, W - 40, H - 55, "PulseBoard", 9, BLUE, "Helvetica-Oblique", align="right")

def labeled_box(c, x, y, w, h, label, fill=None, stroke=SLATE_DARK, font_size=10, font_color=SLATE_DARK):
    """Box with centered label"""
    sketchy_rounded_rect(c, x, y, w, h, fill_color=fill, stroke_color=stroke)
    text(c, x + w/2, y + h/2 - 4, label, font_size, font_color, align="center")

def small_dot(c, cx, cy, r=4, color=BLUE):
    c.saveState()
    c.setFillColor(color)
    c.circle(cx, cy, r, fill=1, stroke=0)
    c.restoreState()

# ============================================================
# PAGE 1: COVER
# ============================================================
def page_cover(c):
    seed_random(1)
    # Background
    c.setFillColor(BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # Large decorative circles (hand-drawn feel)
    c.saveState()
    c.setStrokeColor(BLUE_LIGHT)
    c.setLineWidth(2)
    c.circle(W/2, H/2 + 80, 200, fill=0, stroke=1)
    c.setStrokeColor(HexColor("#eff6ff"))
    c.circle(W/2, H/2 + 80, 240, fill=0, stroke=1)
    c.restoreState()

    # Logo mark — pulse line
    c.saveState()
    c.setStrokeColor(BLUE)
    c.setLineWidth(3)
    p = c.beginPath()
    bx = W/2 - 80
    by = H/2 + 140
    p.moveTo(bx, by)
    p.lineTo(bx + 30, by)
    p.lineTo(bx + 45, by + 40)
    p.lineTo(bx + 60, by - 30)
    p.lineTo(bx + 80, by + 20)
    p.lineTo(bx + 95, by)
    p.lineTo(bx + 130, by)
    p.lineTo(bx + 160, by)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    # Title
    text(c, W/2, H/2 + 60, "PulseBoard", 48, SLATE_DARK, "Helvetica-Bold", "center")
    text(c, W/2, H/2 + 30, "Real-Time Team Analytics Dashboard", 16, SLATE, "Helvetica", "center")

    # Divider
    c.setStrokeColor(BLUE)
    c.setLineWidth(2)
    c.line(W/2 - 60, H/2 + 10, W/2 + 60, H/2 + 10)

    # Subtitle
    text(c, W/2, H/2 - 20, "Complete App Design Showcase", 20, BLUE_DARK, "Helvetica-Bold", "center")
    text(c, W/2, H/2 - 45, "Designed with Excalidraw", 14, SLATE, "Helvetica-Oblique", "center")

    # Feature badges
    badges = ["Architecture", "User Flows", "Wireframes", "ER Diagrams", "CI/CD", "Design System"]
    bx_start = W/2 - 230
    for i, b in enumerate(badges):
        bx = bx_start + (i % 3) * 155
        by = H/2 - 100 - (i // 3) * 35
        sketchy_rounded_rect(c, bx, by, 140, 26, fill_color=BLUE_LIGHT, stroke_color=BLUE)
        text(c, bx + 70, by + 8, b, 10, BLUE_DARK, "Helvetica-Bold", "center")

    # Footer
    text(c, W/2, 60, "20 Pages of Excalidraw Design Artifacts", 11, SLATE, align="center")
    text(c, W/2, 42, "From System Architecture to Production Wireframes", 10, SLATE, align="center")

# ============================================================
# PAGE 2: APP ARCHITECTURE
# ============================================================
def page_architecture(c):
    seed_random(2)
    page_header(c, "System Architecture", "High-level overview of PulseBoard", 2)

    y_top = H - 100

    # Client layer
    text(c, 50, y_top, "CLIENT LAYER", 9, SLATE, "Helvetica-Bold")
    labeled_box(c, 50, y_top - 60, 120, 45, "React SPA", BLUE_LIGHT, BLUE)
    labeled_box(c, 190, y_top - 60, 120, 45, "Mobile PWA", BLUE_LIGHT, BLUE)
    labeled_box(c, 330, y_top - 60, 120, 45, "Admin Panel", BLUE_LIGHT, BLUE)

    # API Gateway
    text(c, 50, y_top - 100, "API LAYER", 9, SLATE, "Helvetica-Bold")
    labeled_box(c, 120, y_top - 160, 280, 45, "API Gateway  /  Load Balancer", AMBER_LIGHT, AMBER)

    # Arrows from clients to API
    for x_off in [110, 250, 390]:
        arrow(c, x_off, y_top - 60, 260, y_top - 110, SLATE)

    # Services
    text(c, 50, y_top - 200, "SERVICES", 9, SLATE, "Helvetica-Bold")
    services = [
        ("Auth\nService", GREEN_LIGHT, GREEN),
        ("Metrics\nService", BLUE_LIGHT, BLUE),
        ("Dashboard\nService", PURPLE_LIGHT, PURPLE),
        ("Notification\nService", AMBER_LIGHT, AMBER),
    ]
    sx = 50
    for i, (name, fc, sc) in enumerate(services):
        x = sx + i * 130
        labeled_box(c, x, y_top - 280, 115, 55, name.split("\n")[0], fc, sc)
        text(c, x + 57, y_top - 270 + 10, name.split("\n")[1] if "\n" in name else "", 8, sc, align="center")
        arrow(c, x + 57, y_top - 160, x + 57, y_top - 220, SLATE)

    # Data layer
    text(c, 50, y_top - 320, "DATA LAYER", 9, SLATE, "Helvetica-Bold")

    # Databases
    labeled_box(c, 50, y_top - 410, 130, 55, "PostgreSQL", SLATE_LIGHT, SLATE)
    text(c, 115, y_top - 400, "Primary DB", 8, SLATE, align="center")

    labeled_box(c, 200, y_top - 410, 130, 55, "Redis", RED_LIGHT, RED)
    text(c, 265, y_top - 400, "Cache / Queue", 8, RED, align="center")

    labeled_box(c, 350, y_top - 410, 130, 55, "ClickHouse", GREEN_LIGHT, GREEN)
    text(c, 415, y_top - 400, "Analytics OLAP", 8, GREEN, align="center")

    # Arrows from services to data
    arrow(c, 110, y_top - 280, 115, y_top - 350, SLATE)
    arrow(c, 240, y_top - 280, 265, y_top - 350, SLATE)
    arrow(c, 370, y_top - 280, 415, y_top - 350, SLATE)

    # External services cloud
    text(c, 50, y_top - 460, "EXTERNAL", 9, SLATE, "Helvetica-Bold")
    sketchy_ellipse(c, 150, y_top - 520, 90, 35, HexColor("#faf5ff"), PURPLE)
    text(c, 150, y_top - 524, "OAuth Providers", 9, PURPLE, align="center")

    sketchy_ellipse(c, 340, y_top - 520, 90, 35, HexColor("#faf5ff"), PURPLE)
    text(c, 340, y_top - 524, "Webhook Sources", 9, PURPLE, align="center")

    # Right side - tech stack box
    tx = 500
    sketchy_rounded_rect(c, tx - 10, y_top - 530, 120, 490, WARM_BG, SLATE)
    text(c, tx + 50, y_top - 20, "Tech Stack", 11, SLATE_DARK, "Helvetica-Bold", "center")

    stack = [
        ("Frontend", "React 18, TypeScript"),
        ("State", "Zustand + TanStack"),
        ("API", "FastAPI (Python)"),
        ("Auth", "OAuth2 + JWT"),
        ("DB", "PostgreSQL 16"),
        ("Cache", "Redis 7"),
        ("Analytics", "ClickHouse"),
        ("Queue", "BullMQ"),
        ("Infra", "AWS ECS + RDS"),
        ("CI/CD", "GitHub Actions"),
        ("Monitor", "Datadog"),
    ]
    for i, (k, v) in enumerate(stack):
        sy = y_top - 55 - i * 42
        text(c, tx, sy, k, 8, BLUE, "Helvetica-Bold")
        text(c, tx, sy - 14, v, 8, SLATE)

# ============================================================
# PAGE 3: USER FLOW
# ============================================================
def page_user_flow(c):
    seed_random(3)
    page_header(c, "User Flow", "End-to-end journey from signup to daily use", 3)

    yt = H - 100
    cx = W / 2

    # Start
    sketchy_ellipse(c, cx, yt, 50, 20, GREEN_LIGHT, GREEN)
    text(c, cx, yt - 5, "Landing Page", 9, GREEN, "Helvetica-Bold", "center")

    # Arrow down
    arrow(c, cx, yt - 20, cx, yt - 55, SLATE)

    # Signup
    labeled_box(c, cx - 60, yt - 100, 120, 35, "Sign Up", BLUE_LIGHT, BLUE)
    arrow(c, cx, yt - 100, cx, yt - 130, SLATE)

    # Decision: has team?
    dy = yt - 170
    sketchy_diamond(c, cx, dy, 30, AMBER_LIGHT, AMBER)
    text(c, cx, dy - 5, "Has", 8, AMBER, "Helvetica-Bold", "center")
    text(c, cx, dy - 16, "Team?", 8, AMBER, "Helvetica-Bold", "center")

    # Yes path (right)
    text(c, cx + 40, dy + 10, "Yes", 8, GREEN, "Helvetica-Bold")
    arrow(c, cx + 30, dy, cx + 100, dy, GREEN)
    labeled_box(c, cx + 100, dy - 18, 110, 35, "Join Team", GREEN_LIGHT, GREEN)

    # No path (left)
    text(c, cx - 55, dy + 10, "No", 8, RED, "Helvetica-Bold")
    arrow(c, cx - 30, dy, cx - 100, dy, RED)
    labeled_box(c, cx - 210, dy - 18, 110, 35, "Create Team", AMBER_LIGHT, AMBER)

    # Both converge down
    arrow(c, cx + 155, dy - 18, cx, dy - 60, SLATE)
    arrow(c, cx - 155, dy - 18, cx, dy - 60, SLATE)

    # Onboarding
    oy = dy - 85
    labeled_box(c, cx - 70, oy, 140, 35, "Onboarding Wizard", PURPLE_LIGHT, PURPLE)
    arrow(c, cx, oy, cx, oy - 30, SLATE)

    # Onboarding steps
    steps = ["Profile Setup", "Connect Data", "Choose Widgets", "Invite Members"]
    sx = 80
    sy = oy - 65
    for i, step in enumerate(steps):
        x = sx + i * 120
        labeled_box(c, x, sy, 105, 30, step, BLUE_LIGHT, BLUE, 8)
        if i < len(steps) - 1:
            arrow(c, x + 105, sy + 15, x + 120, sy + 15, BLUE)
        # Step number
        small_dot(c, x + 10, sy + 30, 8, BLUE)
        text(c, x + 10, sy + 26, str(i + 1), 8, white, "Helvetica-Bold", "center")

    arrow(c, cx, sy, cx, sy - 30, SLATE)

    # Dashboard
    dy2 = sy - 65
    labeled_box(c, cx - 80, dy2, 160, 45, "Main Dashboard", BLUE_LIGHT, BLUE, 12, BLUE_DARK)

    # Daily flow branches
    arrow(c, cx - 80, dy2 + 22, cx - 130, dy2 + 22, SLATE)
    arrow(c, cx + 80, dy2 + 22, cx + 130, dy2 + 22, SLATE)
    arrow(c, cx, dy2, cx, dy2 - 35, SLATE)

    labeled_box(c, cx - 240, dy2 + 5, 110, 35, "View Reports", SLATE_LIGHT, SLATE, 9)
    labeled_box(c, cx + 130, dy2 + 5, 110, 35, "Team Activity", SLATE_LIGHT, SLATE, 9)
    labeled_box(c, cx - 55, dy2 - 65, 110, 35, "Settings", SLATE_LIGHT, SLATE, 9)

    # Decision loop
    dy3 = dy2 - 110
    sketchy_diamond(c, cx, dy3, 25, AMBER_LIGHT, AMBER)
    text(c, cx, dy3 - 5, "Alert?", 8, AMBER, "Helvetica-Bold", "center")

    arrow(c, cx + 25, dy3, cx + 90, dy3, RED)
    labeled_box(c, cx + 90, dy3 - 15, 100, 30, "Investigate", RED_LIGHT, RED, 9)

    arrow(c, cx - 25, dy3, cx - 90, dy3, GREEN)
    text(c, cx - 60, dy3 + 8, "No", 8, GREEN)
    labeled_box(c, cx - 190, dy3 - 15, 100, 30, "Continue", GREEN_LIGHT, GREEN, 9)

# ============================================================
# PAGE 4: DATABASE SCHEMA
# ============================================================
def page_db_schema(c):
    seed_random(4)
    page_header(c, "Database Schema", "Entity Relationship Diagram — PostgreSQL", 4)

    def db_table(c, x, y, name, fields, pk_color=BLUE):
        h = 22 + len(fields) * 18
        # Header
        sketchy_rounded_rect(c, x, y, 150, h, SLATE_LIGHT, SLATE)
        c.setFillColor(pk_color)
        c.roundRect(x, y + h - 22, 150, 22, 8, fill=1, stroke=0)
        c.rect(x, y + h - 22, 150, 12, fill=1, stroke=0)
        text(c, x + 75, y + h - 18, name, 10, white, "Helvetica-Bold", "center")
        # Fields
        for i, (fname, ftype, is_pk) in enumerate(fields):
            fy = y + h - 42 - i * 18
            prefix = "PK " if is_pk else "   "
            text(c, x + 8, fy, prefix + fname, 8, SLATE_DARK if not is_pk else BLUE_DARK, "Helvetica-Bold" if is_pk else "Helvetica")
            text(c, x + 142, fy, ftype, 7, SLATE, align="right")

    # Users table
    db_table(c, 40, 420, "users", [
        ("id", "uuid", True),
        ("email", "varchar", False),
        ("name", "varchar", False),
        ("avatar_url", "text", False),
        ("role", "enum", False),
        ("created_at", "timestamp", False),
        ("team_id", "uuid FK", False),
    ], BLUE)

    # Teams table
    db_table(c, 230, 500, "teams", [
        ("id", "uuid", True),
        ("name", "varchar", False),
        ("slug", "varchar", False),
        ("plan", "enum", False),
        ("created_at", "timestamp", False),
    ], GREEN)

    # Dashboards table
    db_table(c, 420, 420, "dashboards", [
        ("id", "uuid", True),
        ("title", "varchar", False),
        ("team_id", "uuid FK", False),
        ("created_by", "uuid FK", False),
        ("layout", "jsonb", False),
        ("is_default", "boolean", False),
        ("updated_at", "timestamp", False),
    ], PURPLE)

    # Widgets table
    db_table(c, 420, 220, "widgets", [
        ("id", "uuid", True),
        ("dashboard_id", "uuid FK", False),
        ("type", "enum", False),
        ("config", "jsonb", False),
        ("position", "jsonb", False),
        ("data_source", "varchar", False),
    ], AMBER)

    # Metrics table
    db_table(c, 40, 180, "metrics", [
        ("id", "bigserial", True),
        ("team_id", "uuid FK", False),
        ("name", "varchar", False),
        ("value", "numeric", False),
        ("tags", "jsonb", False),
        ("recorded_at", "timestamp", False),
    ], RED)

    # API Keys table
    db_table(c, 230, 250, "api_keys", [
        ("id", "uuid", True),
        ("team_id", "uuid FK", False),
        ("key_hash", "varchar", False),
        ("scopes", "text[]", False),
        ("expires_at", "timestamp", False),
    ], SLATE)

    # Relationships (arrows)
    # users -> teams (many-to-one)
    arrow(c, 190, 490, 230, 540, BLUE)
    text(c, 195, 520, "N:1", 8, BLUE, "Helvetica-Bold")

    # dashboards -> teams
    arrow(c, 420, 510, 380, 540, GREEN)
    text(c, 385, 520, "N:1", 8, GREEN, "Helvetica-Bold")

    # widgets -> dashboards
    arrow(c, 495, 340, 495, 420, AMBER)
    text(c, 500, 385, "N:1", 8, AMBER, "Helvetica-Bold")

    # metrics -> teams
    arrow(c, 115, 310, 305, 500, RED)
    text(c, 170, 420, "N:1", 8, RED, "Helvetica-Bold")

    # api_keys -> teams
    arrow(c, 305, 360, 305, 500, SLATE)

    # Legend
    sketchy_rounded_rect(c, 40, 80, 530, 55, WARM_BG, SLATE)
    text(c, 60, 110, "Legend:", 9, SLATE_DARK, "Helvetica-Bold")
    small_dot(c, 130, 115, 5, BLUE)
    text(c, 140, 110, "PK = Primary Key", 8, SLATE)
    small_dot(c, 260, 115, 5, AMBER)
    text(c, 270, 110, "FK = Foreign Key", 8, SLATE)
    text(c, 390, 110, "N:1 = Many-to-One", 8, SLATE)
    text(c, 60, 92, "All tables include soft-delete (deleted_at) and audit fields (created_by, updated_by)", 8, SLATE)

# ============================================================
# PAGE 5: API ENDPOINT MAP
# ============================================================
def page_api_map(c):
    seed_random(5)
    page_header(c, "API Endpoint Map", "RESTful API routes — color-coded by HTTP method", 5)

    yt = H - 100

    # Method legend
    methods = [
        ("GET", GREEN, GREEN_LIGHT),
        ("POST", BLUE, BLUE_LIGHT),
        ("PUT", AMBER, AMBER_LIGHT),
        ("DELETE", RED, RED_LIGHT),
    ]
    for i, (m, sc, fc) in enumerate(methods):
        x = 50 + i * 100
        sketchy_rounded_rect(c, x, yt - 5, 80, 22, fc, sc)
        text(c, x + 40, yt, m, 9, sc, "Helvetica-Bold", "center")

    # API Tree
    root_x = 60
    root_y = yt - 55
    text(c, root_x, root_y, "/api/v1", 12, SLATE_DARK, "Helvetica-Bold")

    endpoints = [
        ("/auth", [
            ("POST", "/login"),
            ("POST", "/register"),
            ("POST", "/refresh"),
            ("DELETE", "/logout"),
        ]),
        ("/users", [
            ("GET", "/me"),
            ("PUT", "/me"),
            ("GET", "/:id"),
            ("PUT", "/:id/role"),
        ]),
        ("/teams", [
            ("GET", "/"),
            ("POST", "/"),
            ("GET", "/:id"),
            ("PUT", "/:id"),
            ("DELETE", "/:id"),
            ("POST", "/:id/invite"),
        ]),
        ("/dashboards", [
            ("GET", "/"),
            ("POST", "/"),
            ("GET", "/:id"),
            ("PUT", "/:id"),
            ("DELETE", "/:id"),
            ("PUT", "/:id/layout"),
        ]),
        ("/widgets", [
            ("GET", "/types"),
            ("POST", "/"),
            ("PUT", "/:id"),
            ("DELETE", "/:id"),
            ("GET", "/:id/data"),
        ]),
        ("/metrics", [
            ("POST", "/ingest"),
            ("GET", "/query"),
            ("GET", "/aggregate"),
            ("GET", "/export"),
        ]),
    ]

    method_colors = {"GET": GREEN, "POST": BLUE, "PUT": AMBER, "DELETE": RED}
    method_bg = {"GET": GREEN_LIGHT, "POST": BLUE_LIGHT, "PUT": AMBER_LIGHT, "DELETE": RED_LIGHT}

    col_width = 255
    ey = root_y - 30
    for gi, (group, routes) in enumerate(endpoints):
        col = gi // 3
        row = gi % 3
        gx = root_x + col * col_width
        gy = ey - row * 190

        # Group header
        sketchy_rounded_rect(c, gx, gy, 230, 25, SLATE_LIGHT, SLATE_DARK)
        text(c, gx + 10, gy + 7, group, 11, SLATE_DARK, "Helvetica-Bold")

        # Vertical line
        c.setStrokeColor(SLATE)
        c.setLineWidth(1)
        c.line(gx + 15, gy, gx + 15, gy - len(routes) * 24 + 10)

        for ri, (method, path) in enumerate(routes):
            ry = gy - 22 - ri * 24
            # Branch line
            c.line(gx + 15, ry + 8, gx + 30, ry + 8)
            # Method badge
            mc = method_colors[method]
            mb = method_bg[method]
            sketchy_rounded_rect(c, gx + 32, ry, 45, 18, mb, mc)
            text(c, gx + 54, ry + 4, method, 7, mc, "Helvetica-Bold", "center")
            # Path
            text(c, gx + 82, ry + 4, path, 9, SLATE_DARK, "Helvetica")

# ============================================================
# PAGE 6: COMPONENT HIERARCHY
# ============================================================
def page_components(c):
    seed_random(6)
    page_header(c, "Component Hierarchy", "React component tree — App structure", 6)

    cx = W / 2

    def comp_box(c, x, y, name, color=BLUE, w=110, h=28):
        sketchy_rounded_rect(c, x - w/2, y - h/2, w, h, HexColor("#f0f9ff"), color)
        text(c, x, y - 5, name, 9, color, "Helvetica-Bold", "center")

    def comp_line(c, x1, y1, x2, y2):
        c.setStrokeColor(SLATE)
        c.setLineWidth(1)
        c.line(x1, y1, x2, y2)

    # App
    y = H - 110
    comp_box(c, cx, y, "<App />", SLATE_DARK, 100, 30)

    # Providers
    y2 = y - 50
    comp_box(c, cx, y2, "<Providers />", PURPLE, 120)
    comp_line(c, cx, y - 15, cx, y2 + 14)

    # Router
    y3 = y2 - 45
    comp_box(c, cx, y3, "<Router />", AMBER, 100)
    comp_line(c, cx, y2 - 14, cx, y3 + 14)

    # Layout branches
    y4 = y3 - 50
    layouts = [
        (cx - 180, "<AuthLayout />", RED),
        (cx, "<DashLayout />", BLUE),
        (cx + 180, "<AdminLayout />", GREEN),
    ]
    for lx, name, color in layouts:
        comp_box(c, lx, y4, name, color)
        comp_line(c, cx, y3 - 14, lx, y4 + 14)

    # Auth children
    y5 = y4 - 42
    for i, name in enumerate(["<Login />", "<Register />", "<ForgotPW />"]):
        ax = cx - 240 + i * 70
        comp_box(c, ax, y5, name, RED, 80, 24)
        comp_line(c, cx - 180, y4 - 14, ax, y5 + 12)

    # Dashboard children
    y5d = y4 - 42
    dash_children = ["<Sidebar />", "<Header />", "<MainContent />"]
    for i, name in enumerate(dash_children):
        dx = cx - 85 + i * 85
        comp_box(c, dx, y5d, name, BLUE, 90, 24)
        comp_line(c, cx, y4 - 14, dx, y5d + 12)

    # Sidebar children
    y6 = y5d - 40
    for i, name in enumerate(["<NavItem />", "<TeamPicker />"]):
        sx = cx - 120 + i * 80
        comp_box(c, sx, y6, name, BLUE, 85, 22)
        comp_line(c, cx - 85, y5d - 12, sx, y6 + 11)

    # MainContent children
    y6m = y5d - 40
    main_children = ["<KPICards />", "<ChartGrid />", "<ActivityFeed />"]
    for i, name in enumerate(main_children):
        mx = cx + 10 + i * 100
        comp_box(c, mx, y6m, name, BLUE, 95, 22)
        comp_line(c, cx + 85, y5d - 12, mx, y6m + 11)

    # Deep children
    y7 = y6m - 38
    for i, name in enumerate(["<MetricCard />", "<SparkLine />"]):
        kx = cx - 20 + i * 100
        comp_box(c, kx, y7, name, SLATE, 90, 22)
        comp_line(c, cx + 10, y6m - 11, kx, y7 + 11)

    for i, name in enumerate(["<BarChart />", "<LineChart />", "<PieChart />"]):
        chx = cx + 80 + i * 85
        comp_box(c, chx, y7 - 35, name, SLATE, 80, 22)
        comp_line(c, cx + 110, y6m - 11, chx, y7 - 35 + 11)

    # Admin children
    y5a = y4 - 42
    for i, name in enumerate(["<Users />", "<Billing />", "<Audit />"]):
        ax = cx + 120 + i * 75
        comp_box(c, ax, y5a, name, GREEN, 75, 24)
        comp_line(c, cx + 180, y4 - 14, ax, y5a + 12)

    # Legend
    sketchy_rounded_rect(c, 40, 55, 530, 45, WARM_BG, SLATE)
    text(c, 60, 78, "Color Key:", 9, SLATE_DARK, "Helvetica-Bold")
    colors_legend = [
        (SLATE_DARK, "Root"), (PURPLE, "Providers"), (AMBER, "Routing"),
        (BLUE, "Dashboard"), (RED, "Auth"), (GREEN, "Admin"), (SLATE, "Shared"),
    ]
    for i, (col, label) in enumerate(colors_legend):
        small_dot(c, 145 + i * 65, 83, 5, col)
        text(c, 153 + i * 65, 78, label, 8, SLATE)

# ============================================================
# PAGE 7: STATE MANAGEMENT
# ============================================================
def page_state(c):
    seed_random(7)
    page_header(c, "State Management", "Zustand store architecture with data flow", 7)

    yt = H - 100
    cx = W / 2

    # User interaction
    labeled_box(c, cx - 60, yt - 10, 120, 35, "User Action", AMBER_LIGHT, AMBER)
    text(c, cx, yt - 30, "click, type, navigate", 7, SLATE, align="center")
    arrow(c, cx, yt - 10, cx, yt - 55, AMBER)

    # Event handler
    labeled_box(c, cx - 65, yt - 85, 130, 30, "Event Handler", SLATE_LIGHT, SLATE)
    arrow(c, cx, yt - 85, cx, yt - 120, SLATE)

    # Store actions (fan-out)
    text(c, cx, yt - 130, "Zustand Actions", 11, BLUE_DARK, "Helvetica-Bold", "center")

    stores = [
        (80, "authStore", ["login()", "logout()", "refreshToken()"], PURPLE),
        (230, "dashStore", ["fetchDash()", "updateLayout()", "addWidget()"], BLUE),
        (400, "metricsStore", ["query()", "subscribe()", "aggregate()"], GREEN),
    ]

    sy = yt - 180
    for sx, name, actions, color in stores:
        sketchy_rounded_rect(c, sx, sy - len(actions)*18, 140, 25 + len(actions)*18, HexColor("#fafafa"), color)
        text(c, sx + 70, sy, name, 10, color, "Helvetica-Bold", "center")
        for i, act in enumerate(actions):
            text(c, sx + 12, sy - 20 - i*18, act, 8, SLATE_DARK, "Helvetica")
        arrow(c, cx, yt - 140, sx + 70, sy + 5, color)

    # Middleware
    my = sy - len(stores[1][2])*18 - 30
    labeled_box(c, cx - 70, my, 140, 30, "Middleware", AMBER_LIGHT, AMBER)
    text(c, cx, my - 15, "logging, persistence, devtools", 7, SLATE, align="center")

    for sx, _, _, color in stores:
        arrow(c, sx + 70, sy - len(stores[0][2])*18, cx, my + 30, SLATE)

    # API calls
    arrow(c, cx, my, cx, my - 40, SLATE)
    labeled_box(c, cx - 55, my - 70, 110, 30, "API Layer", RED_LIGHT, RED)
    text(c, cx, my - 85, "fetch, axios, WebSocket", 7, SLATE, align="center")

    # Selectors (right side)
    arrow(c, cx + 55, my - 55, cx + 140, my - 55, BLUE)
    text(c, cx + 140, my - 40, "Selectors", 10, BLUE_DARK, "Helvetica-Bold")
    sels = ["useAuth()", "useDashboard()", "useMetrics()", "useTeam()"]
    for i, sel in enumerate(sels):
        text(c, cx + 145, my - 58 - i*18, sel, 9, BLUE, "Helvetica")

    # React re-render
    arrow(c, cx + 230, my - 80, cx + 230, my - 130, GREEN)
    labeled_box(c, cx + 170, my - 165, 120, 30, "React Re-render", GREEN_LIGHT, GREEN)

    # Loop arrow back to top
    c.saveState()
    c.setStrokeColor(SLATE)
    c.setLineWidth(1)
    c.setDash(4, 3)
    c.line(cx + 290, my - 150, cx + 290, yt - 25)
    c.line(cx + 290, yt - 25, cx + 60, yt - 25)
    c.restoreState()
    text(c, cx + 250, yt - 15, "UI updates", 7, SLATE)

# ============================================================
# PAGE 8: AUTH FLOW
# ============================================================
def page_auth(c):
    seed_random(8)
    page_header(c, "Authentication Flow", "OAuth2 + JWT sequence diagram", 8)

    yt = H - 90

    # Participants
    parts = [
        (80, "Browser", BLUE),
        (220, "PulseBoard API", GREEN),
        (380, "Auth Provider", PURPLE),
        (520, "Database", AMBER),
    ]
    for px, name, color in parts:
        sketchy_rounded_rect(c, px - 50, yt, 100, 28, HexColor("#fafafa"), color)
        text(c, px, yt + 8, name, 9, color, "Helvetica-Bold", "center")
        # Lifeline
        c.saveState()
        c.setStrokeColor(color)
        c.setLineWidth(1)
        c.setDash(3, 3)
        c.line(px, yt, px, 80)
        c.restoreState()

    # Messages
    messages = [
        (0, 1, "POST /auth/login", BLUE, True),
        (1, 2, "Redirect to OAuth", PURPLE, True),
        (2, 2, "User authenticates", SLATE, False),
        (2, 1, "Auth code + callback", PURPLE, False),
        (1, 2, "Exchange code for token", PURPLE, True),
        (2, 1, "Access token + profile", GREEN, False),
        (1, 3, "Upsert user record", AMBER, True),
        (3, 1, "User record", AMBER, False),
        (1, 1, "Generate JWT + Refresh", GREEN, False),
        (1, 0, "Set httpOnly cookies", BLUE, False),
        (0, 1, "GET /api/me (with JWT)", BLUE, True),
        (1, 1, "Verify JWT signature", GREEN, False),
        (1, 0, "User profile response", GREEN, False),
    ]

    my = yt - 42
    for i, (frm, to, msg, color, is_solid) in enumerate(messages):
        y = my - i * 42
        fx = parts[frm][0]
        tx = parts[to][0]

        c.saveState()
        c.setStrokeColor(color)
        c.setLineWidth(1.2)
        if not is_solid:
            c.setDash(4, 3)

        if frm == to:
            # Self-message (loop)
            c.line(fx, y, fx + 40, y)
            c.line(fx + 40, y, fx + 40, y - 15)
            c.line(fx + 40, y - 15, fx + 5, y - 15)
            # arrowhead
            p = c.beginPath()
            p.moveTo(fx + 5, y - 15)
            p.lineTo(fx + 12, y - 12)
            p.lineTo(fx + 12, y - 18)
            p.close()
            c.setFillColor(color)
            c.drawPath(p, fill=1, stroke=0)
            text(c, fx + 45, y - 6, msg, 7, color)
        else:
            arrow(c, fx, y, tx, y, color, 1.2)
            mx = (fx + tx) / 2
            text(c, mx, y + 5, msg, 7, color, align="center")
        c.restoreState()

# ============================================================
# PAGE 9: DATA PIPELINE
# ============================================================
def page_pipeline(c):
    seed_random(9)
    page_header(c, "Real-Time Data Pipeline", "WebSocket + streaming architecture", 9)

    yt = H - 100

    # Data Sources (left column)
    text(c, 40, yt, "DATA SOURCES", 9, SLATE, "Helvetica-Bold")
    sources = ["GitHub API", "Jira Webhooks", "Slack Events", "Custom SDK", "CSV Upload"]
    for i, src in enumerate(sources):
        sy = yt - 30 - i * 45
        labeled_box(c, 40, sy, 110, 32, src, PURPLE_LIGHT, PURPLE, 9)
        arrow(c, 150, sy + 16, 185, yt - 120, SLATE)

    # Ingestion
    text(c, 190, yt, "INGESTION", 9, SLATE, "Helvetica-Bold")
    labeled_box(c, 185, yt - 80, 100, 50, "Event\nGateway", AMBER_LIGHT, AMBER)
    text(c, 235, yt - 90, "Validation", 7, SLATE, align="center")
    arrow(c, 285, yt - 55, 325, yt - 55, AMBER)

    # Queue
    labeled_box(c, 325, yt - 80, 80, 50, "Redis\nQueue", RED_LIGHT, RED)
    arrow(c, 405, yt - 55, 440, yt - 55, RED)

    # Processing
    text(c, 440, yt, "PROCESSING", 9, SLATE, "Helvetica-Bold")
    labeled_box(c, 440, yt - 50, 120, 35, "Worker Pool", GREEN_LIGHT, GREEN)

    # Processing branches
    procs = [
        (440, yt - 120, "Aggregate"),
        (440, yt - 160, "Transform"),
        (440, yt - 200, "Enrich"),
    ]
    for px, py, name in procs:
        labeled_box(c, px, py, 120, 30, name, BLUE_LIGHT, BLUE, 9)
        arrow(c, px + 60, yt - 85, px + 60, py + 30, GREEN)

    # Storage
    text(c, 50, yt - 270, "STORAGE", 9, SLATE, "Helvetica-Bold")
    labeled_box(c, 50, yt - 320, 130, 35, "ClickHouse (OLAP)", SLATE_LIGHT, SLATE)
    labeled_box(c, 200, yt - 320, 130, 35, "PostgreSQL (OLTP)", BLUE_LIGHT, BLUE)
    labeled_box(c, 350, yt - 320, 130, 35, "Redis (Cache)", RED_LIGHT, RED)

    for px, py, _ in procs:
        arrow(c, px + 60, py, 265, yt - 280, SLATE)

    # Delivery
    text(c, 50, yt - 380, "DELIVERY", 9, SLATE, "Helvetica-Bold")
    labeled_box(c, 50, yt - 430, 120, 35, "WebSocket Server", GREEN_LIGHT, GREEN)
    labeled_box(c, 190, yt - 430, 120, 35, "REST API", BLUE_LIGHT, BLUE)
    labeled_box(c, 330, yt - 430, 120, 35, "SSE Endpoint", AMBER_LIGHT, AMBER)

    arrow(c, 265, yt - 320, 110, yt - 390, SLATE)
    arrow(c, 265, yt - 320, 250, yt - 390, SLATE)
    arrow(c, 265, yt - 320, 390, yt - 390, SLATE)

    # Dashboard
    labeled_box(c, 160, yt - 510, 200, 45, "PulseBoard Dashboard", BLUE_LIGHT, BLUE, 12, BLUE_DARK)
    arrow(c, 110, yt - 430, 260, yt - 465, GREEN)
    arrow(c, 250, yt - 430, 260, yt - 465, BLUE)
    arrow(c, 390, yt - 430, 260, yt - 465, AMBER)

    # Latency annotations
    sketchy_rounded_rect(c, 440, yt - 400, 120, 100, WARM_BG, SLATE)
    text(c, 450, yt - 320, "Latency Budget", 9, SLATE_DARK, "Helvetica-Bold")
    text(c, 450, yt - 340, "Ingest:    <50ms", 8, GREEN)
    text(c, 450, yt - 355, "Process:  <200ms", 8, AMBER)
    text(c, 450, yt - 370, "Deliver:    <100ms", 8, BLUE)
    text(c, 450, yt - 385, "E2E:        <500ms", 8, SLATE_DARK, "Helvetica-Bold")

# ============================================================
# PAGE 10: CI/CD PIPELINE
# ============================================================
def page_cicd(c):
    seed_random(10)
    page_header(c, "CI/CD Pipeline", "GitHub Actions deployment workflow", 10)

    yt = H - 110
    cx = W / 2

    # Pipeline stages - horizontal flow
    stages = [
        ("Commit", "Push to\nmain/PR", SLATE, SLATE_LIGHT),
        ("Build", "Docker\nbuild", BLUE, BLUE_LIGHT),
        ("Test", "Unit +\nIntegration", AMBER, AMBER_LIGHT),
        ("Security", "SAST +\nDep scan", RED, RED_LIGHT),
        ("Stage", "Deploy to\nstaging", PURPLE, PURPLE_LIGHT),
        ("Approve", "Manual\ngate", AMBER, AMBER_LIGHT),
        ("Prod", "Deploy to\nprod", GREEN, GREEN_LIGHT),
    ]

    sx = 30
    stage_w = 72
    gap = 6
    for i, (name, desc, color, bg) in enumerate(stages):
        x = sx + i * (stage_w + gap)
        sketchy_rounded_rect(c, x, yt, stage_w, 55, bg, color)
        text(c, x + stage_w/2, yt + 35, name, 9, color, "Helvetica-Bold", "center")
        lines = desc.split("\n")
        for li, line in enumerate(lines):
            text(c, x + stage_w/2, yt + 18 - li*12, line, 7, SLATE, align="center")
        if i < len(stages) - 1:
            arrow(c, x + stage_w, yt + 27, x + stage_w + gap, yt + 27, color, 1.5)

    # Detailed breakdown
    y2 = yt - 90
    text(c, 40, y2, "Stage Details", 14, SLATE_DARK, "Helvetica-Bold")

    details = [
        ("Build Stage", BLUE, [
            "1. Checkout code",
            "2. Install dependencies",
            "3. TypeScript compile",
            "4. Build Docker image",
            "5. Push to ECR registry",
        ]),
        ("Test Stage", AMBER, [
            "1. Unit tests (Jest)",
            "2. Integration tests",
            "3. E2E tests (Playwright)",
            "4. Coverage report (>80%)",
            "5. Performance benchmarks",
        ]),
        ("Deploy Stage", GREEN, [
            "1. Terraform plan",
            "2. Database migrations",
            "3. Blue-green deploy",
            "4. Health check verification",
            "5. Smoke tests",
        ]),
    ]

    for i, (title, color, steps) in enumerate(details):
        dx = 40 + i * 185
        dy = y2 - 30
        sketchy_rounded_rect(c, dx, dy - len(steps)*18, 170, 25 + len(steps)*18, HexColor("#fafafa"), color)
        text(c, dx + 85, dy, title, 10, color, "Helvetica-Bold", "center")
        for si, step in enumerate(steps):
            text(c, dx + 12, dy - 20 - si*18, step, 8, SLATE_DARK)

    # Environment flow
    y3 = y2 - 170
    text(c, 40, y3, "Environment Promotion", 12, SLATE_DARK, "Helvetica-Bold")

    envs = [
        ("Development", "Local / Docker", SLATE),
        ("Staging", "staging.pulse.dev", AMBER),
        ("Production", "app.pulseboard.io", GREEN),
    ]
    ex = 60
    for i, (env, url, color) in enumerate(envs):
        x = ex + i * 180
        labeled_box(c, x, y3 - 50, 150, 40, env, HexColor("#fafafa"), color, 11, color)
        text(c, x + 75, y3 - 55, url, 7, SLATE, align="center")
        if i < len(envs) - 1:
            arrow(c, x + 150, y3 - 30, x + 180, y3 - 30, color, 2)

    # Rollback note
    sketchy_rounded_rect(c, 40, y3 - 120, 530, 40, RED_LIGHT, RED)
    text(c, 60, y3 - 95, "Rollback:", 10, RED, "Helvetica-Bold")
    text(c, 120, y3 - 95, "Automated rollback on health check failure. Manual rollback via", 9, SLATE_DARK)
    text(c, 120, y3 - 110, "GitHub Actions re-deploy with previous image tag. RTO < 5 minutes.", 9, SLATE_DARK)

# ============================================================
# PAGE 11: WIREFRAME - DASHBOARD
# ============================================================
def page_wf_dashboard(c):
    seed_random(11)
    page_header(c, "Wireframe: Dashboard", "Main dashboard page — lo-fi layout", 11)

    # Frame
    fx, fy, fw, fh = 40, 80, 530, 620
    sketchy_rounded_rect(c, fx, fy, fw, fh, white, SLATE)

    # Sidebar
    sw = 120
    sketchy_rounded_rect(c, fx, fy, sw, fh, SLATE_LIGHT, SLATE)

    # Logo area
    sketchy_rounded_rect(c, fx + 10, fy + fh - 50, sw - 20, 35, BLUE_LIGHT, BLUE)
    text(c, fx + sw/2, fy + fh - 30, "PulseBoard", 10, BLUE_DARK, "Helvetica-Bold", "center")

    # Nav items
    nav_items = ["Dashboard", "Metrics", "Reports", "Team", "Integrations", "Settings"]
    for i, item in enumerate(nav_items):
        ny = fy + fh - 80 - i * 35
        if i == 0:
            c.setFillColor(BLUE_LIGHT)
            c.roundRect(fx + 8, ny - 2, sw - 16, 26, 5, fill=1, stroke=0)
            text(c, fx + 20, ny + 5, item, 9, BLUE_DARK, "Helvetica-Bold")
        else:
            text(c, fx + 20, ny + 5, item, 9, SLATE)

    # Header bar
    hh = 45
    hx = fx + sw
    hy = fy + fh - hh
    sketchy_rounded_rect(c, hx, hy, fw - sw, hh, white, SLATE)
    text(c, hx + 15, hy + 16, "Dashboard", 14, SLATE_DARK, "Helvetica-Bold")
    # Search bar
    sketchy_rounded_rect(c, hx + 180, hy + 10, 140, 25, SLATE_LIGHT, SLATE)
    text(c, hx + 195, hy + 16, "Search...", 9, SLATE)
    # Avatar
    sketchy_ellipse(c, hx + fw - sw - 30, hy + 22, 14, 14, BLUE_LIGHT, BLUE)
    text(c, hx + fw - sw - 30, hy + 18, "A", 9, BLUE, "Helvetica-Bold", "center")

    # KPI Cards row
    cy = hy - 90
    kpis = [
        ("Total Users", "2,847", "+12%", GREEN),
        ("Active Now", "342", "+5%", BLUE),
        ("Avg Response", "1.2s", "-8%", AMBER),
        ("Error Rate", "0.3%", "-15%", RED),
    ]
    cw = (fw - sw - 50) / 4
    for i, (label, val, change, color) in enumerate(kpis):
        kx = hx + 10 + i * (cw + 5)
        sketchy_rounded_rect(c, kx, cy, cw, 70, white, SLATE)
        text(c, kx + 10, cy + 50, label, 8, SLATE)
        text(c, kx + 10, cy + 30, val, 18, SLATE_DARK, "Helvetica-Bold")
        text(c, kx + 10, cy + 10, change, 9, color, "Helvetica-Bold")

    # Chart area
    chart_y = cy - 200
    chart_w = (fw - sw - 40) / 2

    # Line chart placeholder
    sketchy_rounded_rect(c, hx + 10, chart_y, chart_w - 5, 185, white, SLATE)
    text(c, hx + 20, chart_y + 165, "Active Users (7 days)", 9, SLATE_DARK, "Helvetica-Bold")
    # Fake line chart
    c.saveState()
    c.setStrokeColor(BLUE)
    c.setLineWidth(2)
    p = c.beginPath()
    points = [(0,30),(1,45),(2,40),(3,65),(4,55),(5,80),(6,75)]
    for i, (px, py) in enumerate(points):
        x = hx + 30 + px * 30
        y = chart_y + 20 + py
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    # Bar chart placeholder
    sketchy_rounded_rect(c, hx + chart_w + 15, chart_y, chart_w - 5, 185, white, SLATE)
    text(c, hx + chart_w + 25, chart_y + 165, "Metrics by Category", 9, SLATE_DARK, "Helvetica-Bold")
    # Fake bars
    bars = [60, 90, 45, 75, 55, 80]
    for i, bh in enumerate(bars):
        bx = hx + chart_w + 35 + i * 28
        c.setFillColor(BLUE if i % 2 == 0 else BLUE_LIGHT)
        c.roundRect(bx, chart_y + 15, 18, bh, 3, fill=1, stroke=0)

    # Activity feed
    af_y = chart_y - 95
    sketchy_rounded_rect(c, hx + 10, af_y, fw - sw - 20, 80, white, SLATE)
    text(c, hx + 20, af_y + 60, "Recent Activity", 9, SLATE_DARK, "Helvetica-Bold")
    activities = ["Sarah updated dashboard 'Sales Overview'", "API key rotated by admin", "New team member: Alex joined"]
    for i, act in enumerate(activities):
        small_dot(c, hx + 25, af_y + 42 - i*18, 3, BLUE)
        text(c, hx + 35, af_y + 38 - i*18, act, 8, SLATE)

# ============================================================
# PAGE 12: WIREFRAME - SETTINGS
# ============================================================
def page_wf_settings(c):
    seed_random(12)
    page_header(c, "Wireframe: Settings", "Account settings, team management, integrations", 12)

    fx, fy, fw, fh = 40, 80, 530, 620
    sketchy_rounded_rect(c, fx, fy, fw, fh, white, SLATE)

    # Top tabs
    tabs = ["Profile", "Team", "Billing", "Integrations", "API Keys"]
    tx = fx + 15
    for i, tab in enumerate(tabs):
        tw = 90
        ty = fy + fh - 45
        if i == 0:
            c.setFillColor(BLUE)
            c.roundRect(tx, ty, tw, 28, 5, fill=1, stroke=0)
            text(c, tx + tw/2, ty + 8, tab, 9, white, "Helvetica-Bold", "center")
        else:
            text(c, tx + tw/2, ty + 8, tab, 9, SLATE, align="center")
        tx += tw + 10

    # Profile section
    py = fy + fh - 90
    text(c, fx + 25, py, "Profile Settings", 14, SLATE_DARK, "Helvetica-Bold")

    # Avatar
    sketchy_ellipse(c, fx + 70, py - 50, 30, 30, BLUE_LIGHT, BLUE)
    text(c, fx + 70, py - 55, "AM", 14, BLUE, "Helvetica-Bold", "center")
    text(c, fx + 115, py - 40, "Change Avatar", 9, BLUE)

    # Form fields
    fields = [("Full Name", "Ali Mabsoute"), ("Email", "ali@example.com"), ("Role", "Admin"), ("Timezone", "EST (UTC-5)")]
    ffy = py - 100
    for i, (label, val) in enumerate(fields):
        y = ffy - i * 50
        text(c, fx + 25, y + 18, label, 9, SLATE, "Helvetica-Bold")
        sketchy_rounded_rect(c, fx + 25, y - 8, 230, 28, SLATE_LIGHT, SLATE)
        text(c, fx + 35, y - 1, val, 9, SLATE_DARK)

    # Right column - Notification preferences
    rx = fx + 280
    text(c, rx, py, "Notifications", 12, SLATE_DARK, "Helvetica-Bold")

    notifs = [
        ("Email alerts", True),
        ("Slack integration", True),
        ("Weekly digest", False),
        ("Metric thresholds", True),
        ("Team activity", False),
    ]
    for i, (name, on) in enumerate(notifs):
        ny = py - 30 - i * 32
        text(c, rx, ny, name, 9, SLATE_DARK)
        # Toggle
        tog_x = rx + 180
        if on:
            c.setFillColor(GREEN)
            c.roundRect(tog_x, ny - 3, 36, 18, 9, fill=1, stroke=0)
            c.setFillColor(white)
            c.circle(tog_x + 26, ny + 6, 7, fill=1, stroke=0)
        else:
            c.setFillColor(SLATE_LIGHT)
            c.roundRect(tog_x, ny - 3, 36, 18, 9, fill=1, stroke=0)
            c.setStrokeColor(SLATE)
            c.setLineWidth(1)
            c.circle(tog_x + 10, ny + 6, 7, fill=1, stroke=1)

    # Danger zone
    dzy = fy + 30
    sketchy_rounded_rect(c, fx + 25, dzy, fw - 50, 50, RED_LIGHT, RED)
    text(c, fx + 40, dzy + 28, "Danger Zone", 10, RED, "Helvetica-Bold")
    text(c, fx + 40, dzy + 10, "Delete account and all associated data permanently.", 8, SLATE)
    sketchy_rounded_rect(c, fx + fw - 155, dzy + 10, 100, 26, RED, RED)
    text(c, fx + fw - 105, dzy + 17, "Delete Account", 8, white, "Helvetica-Bold", "center")

    # Save button
    sketchy_rounded_rect(c, fx + 25, dzy + 65, 100, 32, BLUE, BLUE)
    text(c, fx + 75, dzy + 75, "Save Changes", 10, white, "Helvetica-Bold", "center")

# ============================================================
# PAGE 13: ONBOARDING FLOW
# ============================================================
def page_onboarding(c):
    seed_random(13)
    page_header(c, "Wireframe: Onboarding", "4-step wizard flow for new users", 13)

    yt = H - 100

    # Progress bar
    steps = ["Profile", "Team", "Integrations", "Ready!"]
    px = 80
    pw = 100
    for i, step in enumerate(steps):
        x = px + i * (pw + 20)
        # Circle
        if i <= 1:  # completed
            sketchy_ellipse(c, x, yt, 14, 14, BLUE, BLUE)
            text(c, x, yt - 5, str(i+1), 9, white, "Helvetica-Bold", "center")
        else:
            sketchy_ellipse(c, x, yt, 14, 14, SLATE_LIGHT, SLATE)
            text(c, x, yt - 5, str(i+1), 9, SLATE, "Helvetica-Bold", "center")
        text(c, x, yt - 22, step, 9, BLUE if i <= 1 else SLATE, "Helvetica-Bold", "center")
        if i < len(steps) - 1:
            c.setStrokeColor(BLUE if i < 1 else SLATE)
            c.setLineWidth(2)
            c.line(x + 14, yt, x + pw + 6, yt)

    # Step wireframes
    step_frames = [
        ("Step 1: Your Profile", [
            ("Full Name", "text"),
            ("Job Title", "text"),
            ("Avatar", "upload"),
        ]),
        ("Step 2: Create or Join Team", [
            ("Team Name", "text"),
            ("Invite Code", "text"),
            ("Or", "divider"),
        ]),
        ("Step 3: Connect Data Sources", [
            ("GitHub", "toggle"),
            ("Jira", "toggle"),
            ("Slack", "toggle"),
        ]),
        ("Step 4: You're Ready!", [
            ("Dashboard preview", "preview"),
        ]),
    ]

    sy = yt - 60
    col_w = 250
    for i, (title, fields) in enumerate(step_frames):
        col = i % 2
        row = i // 2
        sx = 50 + col * (col_w + 15)
        sy_actual = sy - row * 270

        sketchy_rounded_rect(c, sx, sy_actual - 200, col_w, 240, white, SLATE)
        text(c, sx + 15, sy_actual + 15, title, 11, BLUE_DARK, "Helvetica-Bold")

        fy = sy_actual - 15
        for fi, (fname, ftype) in enumerate(fields):
            y = fy - fi * 50
            if ftype == "text":
                text(c, sx + 15, y, fname, 9, SLATE, "Helvetica-Bold")
                sketchy_rounded_rect(c, sx + 15, y - 28, col_w - 30, 25, SLATE_LIGHT, SLATE)
            elif ftype == "upload":
                text(c, sx + 15, y, fname, 9, SLATE, "Helvetica-Bold")
                sketchy_rounded_rect(c, sx + 15, y - 35, 60, 30, BLUE_LIGHT, BLUE)
                text(c, sx + 45, y - 25, "Upload", 8, BLUE, align="center")
            elif ftype == "toggle":
                sketchy_rounded_rect(c, sx + 15, y - 5, col_w - 30, 35, SLATE_LIGHT, SLATE)
                text(c, sx + 25, y + 5, fname, 10, SLATE_DARK, "Helvetica-Bold")
                # Toggle
                c.setFillColor(GREEN if fi == 0 else SLATE_LIGHT)
                c.roundRect(sx + col_w - 65, y + 2, 32, 16, 8, fill=1, stroke=0)
            elif ftype == "divider":
                c.setStrokeColor(SLATE)
                c.setLineWidth(0.5)
                c.line(sx + 30, y, sx + col_w - 30, y)
                text(c, sx + col_w/2, y - 5, "OR", 9, SLATE, align="center")
            elif ftype == "preview":
                sketchy_rounded_rect(c, sx + 15, y - 120, col_w - 30, 120, BLUE_LIGHT, BLUE)
                text(c, sx + col_w/2, y - 55, "Dashboard Preview", 10, BLUE, align="center")
                sketchy_ellipse(c, sx + col_w/2, y - 80, 20, 20, GREEN_LIGHT, GREEN)
                text(c, sx + col_w/2, y - 85, "OK", 10, GREEN, "Helvetica-Bold", "center")

        # Nav buttons
        if i > 0:
            text(c, sx + 15, sy_actual - 185, "< Back", 9, SLATE)
        btn_label = "Next" if i < 3 else "Get Started"
        sketchy_rounded_rect(c, sx + col_w - 95, sy_actual - 192, 80, 26, BLUE, BLUE)
        text(c, sx + col_w - 55, sy_actual - 185, btn_label, 9, white, "Helvetica-Bold", "center")

# ============================================================
# PAGE 14: DESIGN SYSTEM
# ============================================================
def page_design_system(c):
    seed_random(14)
    page_header(c, "Design System", "Component library — tokens, colors, typography", 14)

    yt = H - 100

    # Color palette
    text(c, 40, yt, "Color Palette", 12, SLATE_DARK, "Helvetica-Bold")
    colors = [
        ("Blue 500", "#3b82f6"), ("Blue 100", "#dbeafe"),
        ("Green 500", "#10b981"), ("Green 100", "#d1fae5"),
        ("Amber 500", "#f59e0b"), ("Amber 100", "#fef3c7"),
        ("Red 500", "#ef4444"), ("Red 100", "#fee2e2"),
        ("Slate 500", "#64748b"), ("Slate 100", "#f1f5f9"),
    ]
    for i, (name, hex_val) in enumerate(colors):
        col = i % 5
        row = i // 5
        x = 40 + col * 105
        y = yt - 25 - row * 50
        c.setFillColor(HexColor(hex_val))
        c.roundRect(x, y, 40, 30, 5, fill=1, stroke=0)
        text(c, x + 48, y + 18, name, 7, SLATE_DARK, "Helvetica-Bold")
        text(c, x + 48, y + 5, hex_val, 7, SLATE)

    # Typography
    y2 = yt - 140
    text(c, 40, y2, "Typography Scale", 12, SLATE_DARK, "Helvetica-Bold")
    typo = [
        ("H1 — 32px Bold", 22, "Helvetica-Bold"),
        ("H2 — 24px Bold", 17, "Helvetica-Bold"),
        ("H3 — 18px Semibold", 14, "Helvetica-Bold"),
        ("Body — 14px Regular", 11, "Helvetica"),
        ("Caption — 12px Regular", 9, "Helvetica"),
        ("Overline — 10px Bold Caps", 8, "Helvetica-Bold"),
    ]
    for i, (label, size, font) in enumerate(typo):
        text(c, 50, y2 - 25 - i * 28, label, size, SLATE_DARK, font)

    # Buttons
    y3 = y2 - 210
    text(c, 40, y3, "Buttons", 12, SLATE_DARK, "Helvetica-Bold")

    btn_styles = [
        ("Primary", BLUE, white),
        ("Secondary", BLUE_LIGHT, BLUE),
        ("Success", GREEN, white),
        ("Danger", RED, white),
        ("Ghost", white, SLATE),
    ]
    for i, (label, bg, fg) in enumerate(btn_styles):
        bx = 40 + i * 100
        sketchy_rounded_rect(c, bx, y3 - 35, 85, 30, bg, SLATE if bg == white else bg)
        text(c, bx + 42, y3 - 26, label, 9, fg, "Helvetica-Bold", "center")

    # Disabled
    text(c, 40, y3 - 60, "Disabled states have 50% opacity", 8, SLATE)

    # Input fields
    y4 = y3 - 90
    text(c, 40, y4, "Input Fields", 12, SLATE_DARK, "Helvetica-Bold")

    input_states = [("Default", SLATE), ("Focus", BLUE), ("Error", RED), ("Disabled", SLATE)]
    for i, (state, color) in enumerate(input_states):
        ix = 40 + i * 130
        text(c, ix, y4 - 18, state, 8, color, "Helvetica-Bold")
        sketchy_rounded_rect(c, ix, y4 - 45, 115, 28, white if state != "Disabled" else SLATE_LIGHT, color, 2 if state == "Focus" else 1)
        text(c, ix + 8, y4 - 38, "Placeholder...", 9, SLATE)

    # Cards & Badges
    y5 = y4 - 80
    text(c, 40, y5, "Badges & Tags", 12, SLATE_DARK, "Helvetica-Bold")
    badges = [
        ("Active", GREEN, GREEN_LIGHT),
        ("Pending", AMBER, AMBER_LIGHT),
        ("Error", RED, RED_LIGHT),
        ("Info", BLUE, BLUE_LIGHT),
        ("Draft", SLATE, SLATE_LIGHT),
    ]
    for i, (label, sc, fc) in enumerate(badges):
        bx = 40 + i * 90
        sketchy_rounded_rect(c, bx, y5 - 25, 75, 22, fc, sc)
        text(c, bx + 37, y5 - 20, label, 8, sc, "Helvetica-Bold", "center")

    # Spacing scale
    y6 = y5 - 60
    text(c, 40, y6, "Spacing Scale", 12, SLATE_DARK, "Helvetica-Bold")
    spacings = [4, 8, 12, 16, 24, 32, 48, 64]
    for i, sp in enumerate(spacings):
        sx = 40 + i * 60
        c.setFillColor(BLUE_LIGHT)
        c.rect(sx, y6 - 30, sp, 16, fill=1, stroke=0)
        text(c, sx, y6 - 42, f"{sp}px", 7, SLATE, "Helvetica-Bold")

# ============================================================
# PAGE 15: MOBILE RESPONSIVE
# ============================================================
def page_mobile(c):
    seed_random(15)
    page_header(c, "Responsive Layouts", "Desktop vs Mobile — side-by-side comparison", 15)

    yt = H - 100

    # Desktop frame
    text(c, 50, yt, "Desktop (1280px)", 11, SLATE_DARK, "Helvetica-Bold")
    dx, dy, dw, dh = 50, yt - 310, 340, 290
    sketchy_rounded_rect(c, dx, dy, dw, dh, white, SLATE)

    # Desktop sidebar
    c.setFillColor(SLATE_LIGHT)
    c.rect(dx, dy, 70, dh, fill=1, stroke=0)
    # Sidebar items
    for i in range(5):
        c.setFillColor(BLUE_LIGHT if i == 0 else SLATE_LIGHT)
        c.roundRect(dx + 5, dy + dh - 50 - i*28, 60, 20, 3, fill=1, stroke=0)

    # Desktop header
    c.setFillColor(SLATE_LIGHT)
    c.rect(dx + 70, dy + dh - 35, dw - 70, 35, fill=1, stroke=0)
    text(c, dx + 85, dy + dh - 22, "Dashboard", 10, SLATE_DARK, "Helvetica-Bold")

    # KPI cards row
    for i in range(4):
        kx = dx + 75 + i * 63
        sketchy_rounded_rect(c, kx, dy + dh - 80, 58, 38, white, SLATE)
        c.setFillColor(BLUE_LIGHT)
        c.rect(kx + 5, dy + dh - 65, 20, 8, fill=1, stroke=0)

    # Charts
    sketchy_rounded_rect(c, dx + 75, dy + dh - 185, 125, 95, white, SLATE)
    sketchy_rounded_rect(c, dx + 205, dy + dh - 185, 125, 95, white, SLATE)

    # Table
    sketchy_rounded_rect(c, dx + 75, dy + 10, 255, 70, white, SLATE)
    for i in range(3):
        c.setFillColor(SLATE_LIGHT if i % 2 == 0 else white)
        c.rect(dx + 78, dy + 55 - i*18, 249, 18, fill=1, stroke=0)

    # Mobile frame
    text(c, 430, yt, "Mobile (375px)", 11, SLATE_DARK, "Helvetica-Bold")
    mx, my, mw, mh = 450, yt - 420, 140, 400
    sketchy_rounded_rect(c, mx, my, mw, mh, white, SLATE, 2)

    # Phone notch
    c.setFillColor(SLATE_DARK)
    c.roundRect(mx + mw/2 - 25, my + mh - 8, 50, 6, 3, fill=1, stroke=0)

    # Mobile header (hamburger menu)
    c.setFillColor(SLATE_LIGHT)
    c.rect(mx, my + mh - 40, mw, 32, fill=1, stroke=0)
    # Hamburger icon
    for i in range(3):
        c.setFillColor(SLATE)
        c.rect(mx + 10, my + mh - 26 - i*6, 16, 2, fill=1, stroke=0)
    text(c, mx + 35, my + mh - 28, "Dashboard", 9, SLATE_DARK, "Helvetica-Bold")

    # Mobile KPI cards (stacked 2x2)
    for i in range(4):
        col = i % 2
        row = i // 2
        kx = mx + 5 + col * 68
        ky = my + mh - 55 - row * 48
        sketchy_rounded_rect(c, kx, ky - 40, 63, 38, white, SLATE)

    # Mobile chart (full width)
    sketchy_rounded_rect(c, mx + 5, my + mh - 195, mw - 10, 80, white, SLATE)

    # Mobile list
    for i in range(3):
        ly = my + mh - 290 - i * 30
        sketchy_rounded_rect(c, mx + 5, ly, mw - 10, 25, SLATE_LIGHT if i % 2 == 0 else white, SLATE)

    # Bottom nav
    c.setFillColor(SLATE_LIGHT)
    c.rect(mx, my, mw, 35, fill=1, stroke=0)
    icons = ["Home", "Stats", "Team", "More"]
    for i, icon in enumerate(icons):
        ix = mx + 10 + i * 33
        text(c, ix + 12, my + 12, icon, 7, BLUE if i == 0 else SLATE, align="center")

    # Breakpoint annotations
    y_ann = my - 20
    text(c, 50, y_ann, "Breakpoints:", 10, SLATE_DARK, "Helvetica-Bold")
    bps = [("< 640px", "Mobile — single column, bottom nav"), ("640-1024px", "Tablet — 2-col grid, collapsible sidebar"), ("> 1024px", "Desktop — full sidebar, multi-column")]
    for i, (bp, desc) in enumerate(bps):
        text(c, 50, y_ann - 20 - i*18, bp, 9, BLUE, "Helvetica-Bold")
        text(c, 150, y_ann - 20 - i*18, desc, 9, SLATE)

# ============================================================
# PAGE 16: ERROR STATES
# ============================================================
def page_errors(c):
    seed_random(16)
    page_header(c, "Error Handling & Edge Cases", "Empty states, loading, offline, errors", 16)

    yt = H - 100

    # 2x2 grid of states
    states = [
        ("Empty State", BLUE, "No data yet", "Connect your first data\nsource to see metrics here.", "Connect Source"),
        ("Error State", RED, "Something went wrong", "Failed to load dashboard.\nPlease try again.", "Retry"),
        ("Loading Skeleton", SLATE, "Loading...", "", ""),
        ("Offline Mode", AMBER, "You're offline", "Changes will sync when\nyou reconnect.", ""),
    ]

    cw, ch = 250, 230
    for i, (title, color, heading, body, btn) in enumerate(states):
        col = i % 2
        row = i // 2
        sx = 45 + col * (cw + 15)
        sy = yt - 15 - row * (ch + 20)

        sketchy_rounded_rect(c, sx, sy - ch, cw, ch, white, color)
        text(c, sx + 10, sy - 15, title, 10, color, "Helvetica-Bold")

        cx_box = sx + cw/2

        if title == "Loading Skeleton":
            # Skeleton lines
            for j in range(5):
                w = random.randint(80, 200)
                c.setFillColor(SLATE_LIGHT)
                c.roundRect(sx + 20, sy - 60 - j*30, w, 14, 4, fill=1, stroke=0)
            # Skeleton circle
            c.setFillColor(SLATE_LIGHT)
            c.circle(sx + 40, sy - 210, 15, fill=1, stroke=0)
            c.roundRect(sx + 65, sy - 215, 120, 10, 3, fill=1, stroke=0)
        else:
            # Icon circle
            sketchy_ellipse(c, cx_box, sy - 80, 25, 25, HexColor("#fafafa"), color)
            icon_text = "!" if title == "Error State" else ("?" if title == "Offline Mode" else "+")
            text(c, cx_box, sy - 85, icon_text, 20, color, "Helvetica-Bold", "center")

            text(c, cx_box, sy - 120, heading, 12, SLATE_DARK, "Helvetica-Bold", "center")

            if body:
                lines = body.split("\n")
                for li, line in enumerate(lines):
                    text(c, cx_box, sy - 140 - li*15, line, 9, SLATE, align="center")

            if btn:
                bw = 100
                sketchy_rounded_rect(c, cx_box - bw/2, sy - ch + 20, bw, 28, color, color)
                text(c, cx_box, sy - ch + 28, btn, 9, white, "Helvetica-Bold", "center")

    # Toast notifications
    ty = yt - 510
    text(c, 45, ty, "Toast Notifications", 12, SLATE_DARK, "Helvetica-Bold")
    toasts = [
        ("Success", "Dashboard saved successfully", GREEN, GREEN_LIGHT),
        ("Error", "Failed to connect to Slack", RED, RED_LIGHT),
        ("Warning", "API rate limit approaching (80%)", AMBER, AMBER_LIGHT),
        ("Info", "New team member joined: Sarah", BLUE, BLUE_LIGHT),
    ]
    for i, (ttype, msg, color, bg) in enumerate(toasts):
        tx = 45 + (i % 2) * 270
        tty = ty - 25 - (i // 2) * 40
        sketchy_rounded_rect(c, tx, tty - 5, 255, 30, bg, color)
        small_dot(c, tx + 15, tty + 7, 5, color)
        text(c, tx + 25, tty + 2, f"{ttype}: {msg}", 8, SLATE_DARK)

# ============================================================
# PAGE 17: SPRINT BOARD
# ============================================================
def page_sprint(c):
    seed_random(17)
    page_header(c, "Sprint Planning Board", "Kanban view — Sprint 14 (Apr 7-20)", 17)

    yt = H - 90

    columns = [
        ("To Do", SLATE, [
            ("PB-142", "Add CSV export", "Feature", BLUE, "M"),
            ("PB-145", "Fix timezone bug", "Bug", RED, "S"),
            ("PB-148", "API rate limiter", "Feature", BLUE, "L"),
        ]),
        ("In Progress", AMBER, [
            ("PB-139", "WebSocket reconnect", "Bug", RED, "M"),
            ("PB-141", "Dashboard templates", "Feature", BLUE, "L"),
        ]),
        ("Review", PURPLE, [
            ("PB-137", "Auth refresh flow", "Feature", BLUE, "M"),
            ("PB-140", "Mobile nav update", "UI", GREEN, "S"),
        ]),
        ("Done", GREEN, [
            ("PB-134", "Metric aggregation", "Feature", BLUE, "L"),
            ("PB-135", "Fix login redirect", "Bug", RED, "S"),
            ("PB-136", "Update docs", "Docs", SLATE, "S"),
        ]),
    ]

    col_w = 130
    col_gap = 5
    sx = 22

    for ci, (col_name, col_color, tickets) in enumerate(columns):
        cx = sx + ci * (col_w + col_gap)

        # Column header
        sketchy_rounded_rect(c, cx, yt, col_w, 28, HexColor("#fafafa"), col_color)
        text(c, cx + 8, yt + 8, col_name, 10, col_color, "Helvetica-Bold")
        text(c, cx + col_w - 20, yt + 8, str(len(tickets)), 9, SLATE, "Helvetica-Bold")

        # Cards
        for ti, (tid, title, ttype, tcolor, size) in enumerate(tickets):
            ty = yt - 15 - ti * 100
            sketchy_rounded_rect(c, cx + 2, ty - 80, col_w - 4, 88, white, SLATE)

            # Ticket ID
            text(c, cx + 10, ty - 5, tid, 7, SLATE, "Helvetica-Bold")

            # Title
            text(c, cx + 10, ty - 22, title, 9, SLATE_DARK, "Helvetica-Bold")

            # Type badge
            sketchy_rounded_rect(c, cx + 10, ty - 48, 50, 16, HexColor("#fafafa"), tcolor)
            text(c, cx + 35, ty - 44, ttype, 7, tcolor, "Helvetica-Bold", "center")

            # Size badge
            size_colors = {"S": GREEN, "M": AMBER, "L": RED}
            sc = size_colors[size]
            sketchy_ellipse(c, cx + col_w - 22, ty - 40, 10, 10, HexColor("#fafafa"), sc)
            text(c, cx + col_w - 22, ty - 44, size, 7, sc, "Helvetica-Bold", "center")

            # Avatar dot
            sketchy_ellipse(c, cx + col_w - 22, ty - 65, 10, 10, BLUE_LIGHT, BLUE)

    # Sprint metrics
    my = 100
    text(c, 40, my + 30, "Sprint Velocity", 11, SLATE_DARK, "Helvetica-Bold")

    metrics = [
        ("Story Points", "21 / 34", BLUE),
        ("Completion", "62%", GREEN),
        ("Bugs Open", "2", RED),
        ("Days Left", "8", AMBER),
    ]
    for i, (label, val, color) in enumerate(metrics):
        mx = 40 + i * 130
        sketchy_rounded_rect(c, mx, my - 20, 120, 42, HexColor("#fafafa"), color)
        text(c, mx + 60, my + 8, val, 14, color, "Helvetica-Bold", "center")
        text(c, mx + 60, my - 8, label, 8, SLATE, align="center")

# ============================================================
# PAGE 18: TEAM TOPOLOGY
# ============================================================
def page_team(c):
    seed_random(18)
    page_header(c, "Team Topology", "Organization chart — PulseBoard team structure", 18)

    yt = H - 110
    cx = W / 2

    # CEO
    labeled_box(c, cx - 55, yt, 110, 35, "CEO / Founder", SLATE_LIGHT, SLATE_DARK, 10, SLATE_DARK)

    # Departments
    depts = [
        (cx - 220, "Product", BLUE, [
            "PM Lead", "Product Designer", "UX Researcher",
        ]),
        (cx - 55, "Engineering", GREEN, [
            "Tech Lead", "Frontend (x2)", "Backend (x2)", "DevOps", "QA",
        ]),
        (cx + 110, "Data", PURPLE, [
            "Data Lead", "Data Engineer", "ML Engineer",
        ]),
        (cx + 270, "Growth", AMBER, [
            "Growth Lead", "Marketing", "Sales",
        ]),
    ]

    dept_y = yt - 60
    for dx, name, color, members in depts:
        # Line from CEO
        c.setStrokeColor(SLATE)
        c.setLineWidth(1)
        c.line(cx, yt, dx + 55, dept_y + 35)

        # Department box
        labeled_box(c, dx, dept_y, 110, 35, name, HexColor("#fafafa"), color, 11, color)

        # Members
        for mi, member in enumerate(members):
            my = dept_y - 30 - mi * 32
            sketchy_rounded_rect(c, dx + 5, my, 100, 25, white, color)
            text(c, dx + 55, my + 7, member, 8, SLATE_DARK, align="center")
            # Connection line
            c.setStrokeColor(color)
            c.setLineWidth(0.5)
            c.line(dx + 55, dept_y, dx + 55, my + 25)

    # Team size summary
    sy = 130
    text(c, 40, sy, "Team Summary", 12, SLATE_DARK, "Helvetica-Bold")

    summary = [
        ("Total", "16", SLATE_DARK),
        ("Product", "3", BLUE),
        ("Engineering", "6", GREEN),
        ("Data", "3", PURPLE),
        ("Growth", "3", AMBER),
    ]
    for i, (dept, count, color) in enumerate(summary):
        sx = 40 + i * 105
        sketchy_rounded_rect(c, sx, sy - 45, 95, 35, HexColor("#fafafa"), color)
        text(c, sx + 48, sy - 20, count, 14, color, "Helvetica-Bold", "center")
        text(c, sx + 48, sy - 36, dept, 8, SLATE, align="center")

# ============================================================
# PAGE 19: CLOUD INFRASTRUCTURE
# ============================================================
def page_infra(c):
    seed_random(19)
    page_header(c, "Cloud Infrastructure", "AWS architecture — production environment", 19)

    yt = H - 95

    # Internet
    sketchy_ellipse(c, W/2, yt, 50, 20, SLATE_LIGHT, SLATE)
    text(c, W/2, yt - 5, "Internet", 9, SLATE, "Helvetica-Bold", "center")

    # CloudFront CDN
    arrow(c, W/2, yt - 20, W/2, yt - 50, SLATE)
    labeled_box(c, W/2 - 65, yt - 85, 130, 30, "CloudFront CDN", AMBER_LIGHT, AMBER, 9)

    # VPC boundary
    vpc_y = yt - 130
    vpc_h = 430
    sketchy_rounded_rect(c, 30, vpc_y - vpc_h, W - 60, vpc_h, HexColor("#fafafe"), BLUE)
    text(c, 45, vpc_y - 8, "VPC (10.0.0.0/16)", 10, BLUE, "Helvetica-Bold")

    # Public subnet
    pub_y = vpc_y - 30
    sketchy_rounded_rect(c, 45, pub_y - 80, W/2 - 60, 80, HexColor("#f0fdf4"), GREEN)
    text(c, 55, pub_y - 8, "Public Subnet", 8, GREEN, "Helvetica-Bold")

    # ALB
    arrow(c, W/2, yt - 85, W/2 - 50, pub_y - 25, SLATE)
    labeled_box(c, 60, pub_y - 65, 120, 30, "ALB", GREEN_LIGHT, GREEN, 9)
    text(c, 120, pub_y - 70, "Load Balancer", 7, SLATE, align="center")

    # NAT Gateway
    labeled_box(c, 200, pub_y - 65, 80, 30, "NAT GW", AMBER_LIGHT, AMBER, 8)

    # Private subnet
    priv_y = pub_y - 100
    sketchy_rounded_rect(c, 45, priv_y - 200, W - 90, 200, HexColor("#fefce8"), AMBER)
    text(c, 55, priv_y - 8, "Private Subnet", 8, AMBER, "Helvetica-Bold")

    # ECS Cluster
    sketchy_rounded_rect(c, 60, priv_y - 120, 200, 100, HexColor("#fafafa"), BLUE)
    text(c, 70, priv_y - 28, "ECS Cluster", 9, BLUE, "Helvetica-Bold")

    # Tasks
    tasks = [("API (x3)", BLUE), ("Worker (x2)", GREEN), ("WebSocket", PURPLE)]
    for i, (name, color) in enumerate(tasks):
        tx = 75 + i * 60
        sketchy_rounded_rect(c, tx, priv_y - 110, 55, 35, white, color)
        text(c, tx + 27, priv_y - 90, name, 7, color, "Helvetica-Bold", "center")

    arrow(c, 120, pub_y - 65, 160, priv_y - 20, SLATE)

    # RDS
    labeled_box(c, 290, priv_y - 80, 100, 45, "RDS\nPostgreSQL", BLUE_LIGHT, BLUE, 9)
    text(c, 340, priv_y - 90, "Multi-AZ", 7, SLATE, align="center")
    arrow(c, 260, priv_y - 70, 290, priv_y - 55, SLATE)

    # ElastiCache
    labeled_box(c, 290, priv_y - 145, 100, 45, "ElastiCache\nRedis", RED_LIGHT, RED, 9)
    text(c, 340, priv_y - 155, "Cluster Mode", 7, SLATE, align="center")
    arrow(c, 260, priv_y - 90, 290, priv_y - 120, SLATE)

    # ClickHouse on EC2
    labeled_box(c, 420, priv_y - 80, 100, 45, "ClickHouse\n(EC2)", GREEN_LIGHT, GREEN, 9)
    arrow(c, 260, priv_y - 70, 420, priv_y - 55, SLATE)

    # S3
    labeled_box(c, 420, priv_y - 145, 100, 45, "S3\nAssets + Logs", AMBER_LIGHT, AMBER, 9)

    # Monitoring
    mon_y = priv_y - 220
    text(c, 50, mon_y, "MONITORING", 8, SLATE, "Helvetica-Bold")

    mon_services = [("Datadog", PURPLE), ("CloudWatch", AMBER), ("PagerDuty", GREEN), ("Sentry", RED)]
    for i, (name, color) in enumerate(mon_services):
        mx = 50 + i * 130
        labeled_box(c, mx, mon_y - 35, 115, 25, name, HexColor("#fafafa"), color, 8)

# ============================================================
# PAGE 20: KPI DASHBOARD MOCKUP
# ============================================================
def page_dashboard_final(c):
    seed_random(20)
    page_header(c, "Dashboard Design", "High-fidelity KPI dashboard mockup", 20)

    yt = H - 80
    fx, fy = 40, 70
    fw, fh = W - 80, yt - fy

    # Main frame
    sketchy_rounded_rect(c, fx, fy, fw, fh, white, SLATE)

    # Sidebar
    sw = 55
    c.setFillColor(SLATE_DARK)
    c.rect(fx, fy, sw, fh, fill=1, stroke=0)

    # Sidebar icons (dots)
    for i in range(6):
        color = BLUE if i == 0 else HexColor("#475569")
        sketchy_ellipse(c, fx + sw/2, yt - 50 - i*35, 8, 8, color, color)

    # Header
    hx = fx + sw
    hy = yt - 40
    c.setFillColor(HexColor("#fafafa"))
    c.rect(hx, hy, fw - sw, 40, fill=1, stroke=0)
    text(c, hx + 15, hy + 14, "Team Analytics", 13, SLATE_DARK, "Helvetica-Bold")
    text(c, hx + 140, hy + 14, "Last 7 days", 9, SLATE)

    # Date range selector
    sketchy_rounded_rect(c, hx + fw - sw - 140, hy + 8, 120, 24, SLATE_LIGHT, SLATE)
    text(c, hx + fw - sw - 80, hy + 14, "Mar 30 - Apr 5", 8, SLATE_DARK, align="center")

    # KPI row
    ky = hy - 75
    kpis = [
        ("Total Signups", "12,847", "+18.2%", GREEN, "This month"),
        ("Active Users", "3,421", "+5.7%", GREEN, "Daily average"),
        ("Avg. Session", "4m 32s", "-2.1%", RED, "Per user"),
        ("Revenue", "$48.2K", "+12.4%", GREEN, "MRR"),
    ]
    kw = (fw - sw - 50) / 4
    for i, (label, val, change, chg_color, sub) in enumerate(kpis):
        kx = hx + 10 + i * (kw + 5)
        sketchy_rounded_rect(c, kx, ky, kw, 60, white, SLATE)
        text(c, kx + 10, ky + 42, label, 8, SLATE)
        text(c, kx + 10, ky + 24, val, 16, SLATE_DARK, "Helvetica-Bold")
        text(c, kx + 10, ky + 8, change, 9, chg_color, "Helvetica-Bold")
        text(c, kx + kw - 10, ky + 8, sub, 7, SLATE, align="right")

    # Charts row
    chart_y = ky - 165
    chart_w1 = (fw - sw - 30) * 0.6
    chart_w2 = (fw - sw - 30) * 0.4 - 5

    # Line chart
    sketchy_rounded_rect(c, hx + 10, chart_y, chart_w1, 150, white, SLATE)
    text(c, hx + 20, chart_y + 132, "User Growth Trend", 10, SLATE_DARK, "Helvetica-Bold")

    # Draw actual line chart
    c.saveState()
    # Grid lines
    c.setStrokeColor(HexColor("#f1f5f9"))
    c.setLineWidth(0.5)
    for i in range(5):
        gy = chart_y + 15 + i * 22
        c.line(hx + 25, gy, hx + chart_w1 - 10, gy)

    # Line 1
    c.setStrokeColor(BLUE)
    c.setLineWidth(2)
    pts1 = [(0,20),(1,35),(2,30),(3,50),(4,45),(5,65),(6,60),(7,75),(8,70),(9,85),(10,90)]
    p = c.beginPath()
    for i, (px, py) in enumerate(pts1):
        x = hx + 30 + px * (chart_w1 - 50) / 10
        y = chart_y + 15 + py
        if i == 0: p.moveTo(x, y)
        else: p.lineTo(x, y)
    c.drawPath(p, stroke=1, fill=0)

    # Line 2
    c.setStrokeColor(GREEN)
    p = c.beginPath()
    for i, (px, py) in enumerate(pts1):
        x = hx + 30 + px * (chart_w1 - 50) / 10
        y = chart_y + 10 + py * 0.6
        if i == 0: p.moveTo(x, y)
        else: p.lineTo(x, y)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    # Legend
    small_dot(c, hx + chart_w1 - 100, chart_y + 135, 4, BLUE)
    text(c, hx + chart_w1 - 92, chart_y + 132, "Signups", 7, SLATE)
    small_dot(c, hx + chart_w1 - 50, chart_y + 135, 4, GREEN)
    text(c, hx + chart_w1 - 42, chart_y + 132, "Active", 7, SLATE)

    # Donut chart
    dx = hx + chart_w1 + 15
    sketchy_rounded_rect(c, dx, chart_y, chart_w2, 150, white, SLATE)
    text(c, dx + 10, chart_y + 132, "Traffic Sources", 10, SLATE_DARK, "Helvetica-Bold")

    # Draw donut segments
    donut_cx = dx + chart_w2/2
    donut_cy = chart_y + 65
    donut_r = 35
    segments = [(120, BLUE), (90, GREEN), (80, AMBER), (70, PURPLE)]
    start = 0
    for angle, color in segments:
        c.saveState()
        c.setFillColor(color)
        c.setStrokeColor(white)
        c.setLineWidth(2)
        p = c.beginPath()
        p.moveTo(donut_cx, donut_cy)
        p.arcTo(donut_cx - donut_r, donut_cy - donut_r, donut_cx + donut_r, donut_cy + donut_r, start, angle)
        p.close()
        c.drawPath(p, fill=1, stroke=1)
        start += angle
        c.restoreState()
    # Center hole
    c.setFillColor(white)
    c.circle(donut_cx, donut_cy, 18, fill=1, stroke=0)

    # Donut legend
    sources = [("Direct", BLUE), ("Organic", GREEN), ("Referral", AMBER), ("Social", PURPLE)]
    for i, (src, color) in enumerate(sources):
        small_dot(c, dx + 10, chart_y + 20 - i*14, 4, color)
        text(c, dx + 18, chart_y + 17 - i*14, src, 7, SLATE)

    # Bottom table
    ty = chart_y - 15
    sketchy_rounded_rect(c, hx + 10, fy + 10, fw - sw - 20, ty - fy - 10, white, SLATE)
    text(c, hx + 20, ty - 12, "Recent Events", 10, SLATE_DARK, "Helvetica-Bold")

    # Table header
    c.setFillColor(SLATE_LIGHT)
    c.rect(hx + 12, ty - 35, fw - sw - 24, 18, fill=1, stroke=0)
    headers = ["Event", "User", "Time", "Status"]
    hx_positions = [hx + 20, hx + 180, hx + 300, hx + 390]
    for hi, header in enumerate(headers):
        text(c, hx_positions[hi], ty - 30, header, 8, SLATE, "Helvetica-Bold")

    # Table rows
    rows = [
        ("Dashboard created", "sarah@co.io", "2 min ago", "Success", GREEN),
        ("API key generated", "alex@co.io", "15 min ago", "Success", GREEN),
        ("Login failed", "unknown", "1 hr ago", "Error", RED),
        ("Widget added", "ali@co.io", "2 hrs ago", "Success", GREEN),
    ]
    for ri, (event, user, time, status, scolor) in enumerate(rows):
        ry = ty - 52 - ri * 22
        if ri % 2 == 0:
            c.setFillColor(HexColor("#fafafa"))
            c.rect(hx + 12, ry - 3, fw - sw - 24, 18, fill=1, stroke=0)
        text(c, hx_positions[0], ry, event, 8, SLATE_DARK)
        text(c, hx_positions[1], ry, user, 8, SLATE)
        text(c, hx_positions[2], ry, time, 8, SLATE)
        sketchy_rounded_rect(c, hx_positions[3] - 2, ry - 3, 50, 16, HexColor("#fafafa"), scolor)
        text(c, hx_positions[3] + 23, ry, status, 7, scolor, "Helvetica-Bold", "center")

# ============================================================
# BUILD PDF
# ============================================================
def build():
    output = r"C:\Users\alima\excalidraw-browser\PulseBoard-Excalidraw-Design-System.pdf"
    pdf = canvas.Canvas(output, pagesize=letter)
    pdf.setTitle("PulseBoard — Excalidraw Design System Showcase")
    pdf.setAuthor("Ali Mabsoute")

    pages = [
        page_cover,
        page_architecture,
        page_user_flow,
        page_db_schema,
        page_api_map,
        page_components,
        page_state,
        page_auth,
        page_pipeline,
        page_cicd,
        page_wf_dashboard,
        page_wf_settings,
        page_onboarding,
        page_design_system,
        page_mobile,
        page_errors,
        page_sprint,
        page_team,
        page_infra,
        page_dashboard_final,
    ]

    for i, page_fn in enumerate(pages):
        print(f"Rendering page {i+1}/20: {page_fn.__name__}")
        page_fn(pdf)
        if i < len(pages) - 1:
            pdf.showPage()

    pdf.save()
    print(f"\nDone! Saved to {output}")

if __name__ == "__main__":
    build()
