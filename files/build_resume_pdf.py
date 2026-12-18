from pathlib import Path
from html import unescape
from PIL import Image, ImageDraw

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image as RLImage, KeepTogether, PageBreak,
    PageTemplate, Paragraph, Spacer, Table, TableStyle, NextPageTemplate,
)


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = Path(__file__).resolve().parent / "MohammadSaeedRajabi_FAU.pdf"
PORTRAIT = ROOT / "images" / "mypic1.png"
ROUND_PORTRAIT = Path("/tmp/saeed_cv_portrait.png")
PAGE_W, PAGE_H = A4
INK = colors.HexColor("#152432")
BODY = colors.HexColor("#27404f")
MUTED = colors.HexColor("#627d8c")
LINE = colors.HexColor("#d4e0e5")
ACCENT = colors.HexColor("#00979d")
PALE = colors.HexColor("#edf4f7")
HEADER = colors.HexColor("#101c27")


def make_round_portrait():
    image = Image.open(PORTRAIT).convert("RGBA")
    side = min(image.size)
    left = (image.width - side) // 2
    top = int((image.height - side) * 0.20)
    top = max(0, min(top, image.height - side))
    image = image.crop((left, top, left + side, top + side)).resize((420, 420))
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).ellipse((2, 2, 418, 418), fill=255)
    image.putalpha(mask)
    image.save(ROUND_PORTRAIT)


base = getSampleStyleSheet()
styles = {
    "body": ParagraphStyle("BodyCV", parent=base["BodyText"], fontName="Helvetica", fontSize=8.45, leading=11.15, textColor=BODY, spaceAfter=2.2),
    "small": ParagraphStyle("SmallCV", parent=base["BodyText"], fontName="Helvetica", fontSize=7.9, leading=10.2, textColor=BODY, spaceAfter=1.4),
    "muted": ParagraphStyle("MutedCV", parent=base["BodyText"], fontName="Helvetica-Oblique", fontSize=7.8, leading=10, textColor=MUTED, spaceAfter=1.2),
    "job": ParagraphStyle("JobCV", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=9.0, leading=11, textColor=INK),
    "date": ParagraphStyle("DateCV", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=7.8, leading=10, textColor=ACCENT, alignment=TA_RIGHT),
    "project": ParagraphStyle("ProjectCV", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=8.45, leading=10, textColor=INK, spaceAfter=1.1),
    "projectbody": ParagraphStyle("ProjectBodyCV", parent=base["BodyText"], fontName="Helvetica", fontSize=7.7, leading=9.6, textColor=BODY),
    "tag": ParagraphStyle("TagCV", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=7.0, leading=9, textColor=ACCENT, alignment=TA_RIGHT),
    "thesis": ParagraphStyle("ThesisCV", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=10.0, leading=12, textColor=INK, spaceAfter=2),
    "label": ParagraphStyle("LabelCV", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=8.0, leading=9.4, textColor=INK),
    "value": ParagraphStyle("ValueCV", parent=base["BodyText"], fontName="Helvetica", fontSize=7.9, leading=10, textColor=BODY),
}


class SectionHeading(Spacer):
    def __init__(self, text, width=180 * mm):
        super().__init__(width, 17)
        self.text = unescape(text).upper()
        self.width = width

    def draw(self):
        self.canv.setFillColor(ACCENT)
        self.canv.roundRect(0, 2, 3.5, 11, 1.6, fill=1, stroke=0)
        self.canv.setFillColor(INK)
        self.canv.setFont("Helvetica-Bold", 9.5)
        self.canv.drawString(10, 4, self.text)
        text_width = self.canv.stringWidth(self.text, "Helvetica-Bold", 9.5)
        self.canv.setStrokeColor(LINE)
        self.canv.setLineWidth(.55)
        self.canv.line(18 + text_width, 7, self.width, 7)


def bullet(text):
    return Paragraph(f'<font color="#00979d">•</font>&nbsp;&nbsp;{text}', styles["small"])


def header_first(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(HEADER)
    canvas.rect(0, PAGE_H - 142, PAGE_W, 142, fill=1, stroke=0)
    canvas.setFillColor(ACCENT)
    canvas.rect(0, PAGE_H - 142, 8, 142, fill=1, stroke=0)
    x = 48
    y = PAGE_H - 43
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 23)
    canvas.drawString(x, y, "Mohammad Saeed Rajabi")
    canvas.setFillColor(colors.HexColor("#4bd1dc"))
    canvas.setFont("Helvetica-Bold", 8.4)
    canvas.drawString(x, y - 20, "EMBEDDED SYSTEMS ENGINEER  |  COMPUTER ARCHITECTURE RESEARCHER")
    canvas.setFillColor(colors.HexColor("#c5d4db"))
    canvas.setFont("Helvetica", 8.1)
    canvas.drawString(x, y - 47, "Tehran, Iran")
    canvas.setFillColor(colors.HexColor("#75d9dc"))
    canvas.drawString(x, y - 63, "saeedrajabi.ce@gmail.com   ·   saeed.rajabi@aut.ac.ir")
    canvas.setFillColor(colors.HexColor("#b8cbd4"))
    canvas.drawString(x, y - 79, "rajabisaeed.ir   ·   GitHub: saeedce   ·   Google Scholar")
    canvas.setFillColor(colors.HexColor("#75d9dc"))
    canvas.setFont("Helvetica-Bold", 7.2)
    canvas.drawString(x, y - 91, "RESEARCH PROFILE  ·  DESIGN AUTOMATION FOR EMBEDDED AI")
    canvas.drawImage(str(ROUND_PORTRAIT), PAGE_W - 112, PAGE_H - 123, 66, 66, mask="auto")
    canvas.setStrokeColor(colors.HexColor("#4bd1dc"))
    canvas.setLineWidth(1)
    canvas.circle(PAGE_W - 79, PAGE_H - 90, 35, fill=0, stroke=1)
    draw_footer(canvas, 1)
    canvas.restoreState()


def header_later(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(HEADER)
    canvas.rect(0, PAGE_H - 47, PAGE_W, 47, fill=1, stroke=0)
    canvas.setFillColor(ACCENT)
    canvas.rect(0, PAGE_H - 47, 8, 47, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(48, PAGE_H - 21, "Mohammad Saeed Rajabi")
    canvas.setFillColor(colors.HexColor("#60d5dc"))
    canvas.setFont("Helvetica", 7)
    canvas.drawString(48, PAGE_H - 35, "EMBEDDED SYSTEMS  ·  COMPUTER ARCHITECTURE")
    canvas.drawRightString(PAGE_W - 43, PAGE_H - 29, "rajabisaeed.ir")
    draw_footer(canvas, doc.page)
    canvas.restoreState()


def draw_footer(canvas, page_num):
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(.6)
    canvas.line(45, 30, PAGE_W - 43, 30)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 6.8)
    canvas.drawString(45, 18, "MOHAMMAD SAEED RAJABI  ·  RESEARCH CV")
    canvas.setFillColor(ACCENT)
    canvas.setFont("Helvetica-Bold", 7.4)
    canvas.drawRightString(PAGE_W - 43, 18, f"{page_num:02d}")


first = Frame(45, 42, PAGE_W - 88, PAGE_H - 197, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="first")
later = Frame(45, 42, PAGE_W - 88, PAGE_H - 94, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="later")
doc = BaseDocTemplate(str(OUTPUT), pagesize=A4, pageTemplates=[
    PageTemplate(id="First", frames=[first], onPage=header_first),
    PageTemplate(id="Later", frames=[later], onPage=header_later),
], title="Mohammad Saeed Rajabi | Research CV", author="Mohammad Saeed Rajabi", subject="Embedded systems, computer architecture, and automotive test systems")


story = []
story += [SectionHeading("Profile"), Paragraph("Computer architecture researcher and embedded systems engineer with research in memory systems, STT-MRAM, energy-aware memory management, IoT, and gem5 simulation. Since 2023, independent embedded projects have covered microcontrollers, firmware, and self-hosted infrastructure. Professional R&amp;D experience in automotive test equipment ran from September 2024 to March 2026, supporting production and after-sales service through test hardware, firmware, and operator software.", styles["body"]), Spacer(1, 2)]
story += [SectionHeading("Research Interests"), Paragraph("Computer architecture and memory systems&nbsp;&nbsp; <font color='#00979d'>·</font> &nbsp;Embedded systems and hardware/software co-design&nbsp;&nbsp; <font color='#00979d'>·</font> &nbsp;Low-power computing&nbsp;&nbsp; <font color='#00979d'>·</font> &nbsp;STT-MRAM and memory management&nbsp;&nbsp; <font color='#00979d'>·</font> &nbsp;IoT systems&nbsp;&nbsp; <font color='#00979d'>·</font> &nbsp;Design automation for embedded AI", styles["body"]), Spacer(1, 2)]
story.append(SectionHeading("Experience"))


def job(title, date, org, bullets):
    rows = [[Paragraph(title, styles["job"]), Paragraph(date, styles["date"])], [Paragraph(org, styles["muted"]), ""]]
    table = Table(rows, colWidths=[125 * mm, 40 * mm], hAlign="LEFT")
    table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("SPAN", (0, 1), (1, 1)), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return KeepTogether([table] + [bullet(item) for item in bullets] + [Spacer(1, 4)])


story.append(job("R&amp;D Engineer, Embedded Systems", "September 2024 – March 2026", "Mobin Saman Company · Tehran", [
    "Developed testers and debuggers for automotive production lines, including wire-harness, seat-heater, switch, and actuator test equipment.",
    "Worked across STM32 and NXP firmware, circuit and PCB design in Altium, and Qt operator interfaces.",
    "Implemented Wi-Fi test-result collection with SQL storage; worked with SPI, UART, I2C, CAN/FDCAN, Flash, and Serial-to-Ethernet conversion.",
    "Supported both manufacturing workflows and after-sales service.",
]))
story.append(job("FPGA Instructor", "December 2023 – July 2024", "Amirkabir University of Technology · Tehran · Under the supervision of Dr. Hamidreza Zarandi", [
    "Taught the undergraduate Computer Architecture Laboratory using VHDL, Xilinx ISE, and Spartan-3.",
]))
story.append(job("Independent Embedded Systems &amp; Infrastructure Projects", "2023 – Present", "Independent work", [
    "Built MQTT monitoring projects and hardware with AVR, ARM, and ESP microcontrollers; configured virtualized networks with Proxmox and MikroTik.",
]))
story += [SectionHeading("Education")]
education = [
    [Paragraph("<b>M.Sc. Computer Architecture</b><br/>Amirkabir University of Technology", styles["small"]), Paragraph("2023–2026<br/>GPA 18.5 / 20", styles["date"])],
    [Paragraph("<b>B.Sc. Computer Engineering</b><br/>Semnan University", styles["small"]), Paragraph("2018–2023<br/>GPA 16.5 / 20", styles["date"])],
]
etable = Table(education, colWidths=[125 * mm, 40 * mm], hAlign="LEFT")
etable.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f0f6f8")), ("LINEBELOW", (0, 0), (-1, -2), .5, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
story.append(etable)

story += [NextPageTemplate("Later"), PageBreak(), SectionHeading("Selected Engineering Projects")]


def project(title, description, tag):
    table = Table([[Paragraph(title, styles["project"]), Paragraph(tag, styles["tag"])], [Paragraph(description, styles["projectbody"]), ""]], colWidths=[127 * mm, 38 * mm], hAlign="LEFT")
    table.setStyle(TableStyle([("SPAN", (0, 1), (1, 1)), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f0f6f8")), ("BOX", (0, 0), (-1, -1), .5, LINE), ("LINEBEFORE", (0, 0), (0, -1), 2, ACCENT), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return KeepTogether([table, Spacer(1, 4)])


story += [
    project("Water Purification Service Manager", "Desktop app for tracking customers and service visits for water-purifier businesses. Includes Jalali-date search, JSON backup and restore, and an optional API for remote backups.", "Qt 6 · C++17 · QML"),
    project("STM32 CAN Communication", "Implemented CAN 2.0A communication on STM32, sending and receiving frames between nodes on a shared bus.", "STM32 · CAN 2.0A"),
    project("STM32 Bootloader", "Basic bootloader project covering firmware programming, startup flow, and transfer of control to the application.", "STM32 · C/C++"),
    project("Custom Linux Kernel for Raspberry Pi 3", "Built and configured a custom Linux kernel for Raspberry Pi 3.", "Linux · Raspberry Pi"),
    project("Private DevOps &amp; Collaboration Services", "Self-hosted GitLab for repositories and CI/CD, Rocket.Chat for team messages, and Jitsi Meet for calls. The server also runs an MQTT broker; SMB file sharing and cloud storage can be added. A deployment guide is available for Jitsi Meet.", "Self-hosted · DevOps"),
    project("MQTT Smart Relay &amp; Remote Control", "ESP32 reads temperature and switch inputs, then controls relay outputs. MQTT connects to a self-hosted broker for remote monitoring and control.", "ESP32 · ADC · MQTT"),
    project("Interactive Talking Cactus &amp; Baby Monitor", "Bachelor’s project: an ESP32 processes microphone audio and plays it faster through an amplifier and speaker to create a higher-pitched cartoon voice. Wi-Fi streams room audio to a phone for remote baby monitoring.", "MEMS mic · ESP32 · Wi-Fi"),
    SectionHeading("Academic &amp; Industry Projects"),
]
for item in [
    "<b>National Iranian Tanker Company (NITC) – Ship Data Aggregation:</b> designed a centralized platform to collect, integrate, and normalize operational data from sensors and systems, with stable data transmission.",
    "<b>HDFS, Hadoop YARN, and gem5:</b> worked with distributed storage on Hadoop/YARN alongside full-system simulation in gem5.",
    "<b>4 MB RAM in HSPICE:</b> transistor-level circuit design and analysis.",
    "<b>Sign-language-to-speech glove:</b> conceptual design and implementation of a glove that translates gestures into speech.",
]:
    story.append(bullet(item))
story += [Spacer(1, 3), SectionHeading("Publications"), Paragraph("<b>Beyond One-Hot: CatBoost for Heating and Cooling Load Prediction</b><br/>Shayan Naghizadeh, Mohammad Saeed Rajabi (second author), and Ehsan Nazarfard. 16th International Conference on Information and Knowledge Technology (IKT), 2025. The study evaluated CatBoost on ENB2012 and reported lower prediction error than the compared models.", styles["small"])]
manuscripts = Table([[Paragraph("<b>One manuscript under review</b>", styles["small"]), Paragraph("<b>One manuscript in preparation</b>", styles["small"])]], colWidths=[82.5 * mm, 82.5 * mm])
manuscripts.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .5, LINE), ("INNERGRID", (0, 0), (-1, -1), .5, LINE), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f0f6f8")), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
story += [Spacer(1, 3), manuscripts, NextPageTemplate("Later"), PageBreak(), SectionHeading("Master’s Thesis Research"), Paragraph("Energy-Aware Memory Management for IoT Devices Based on Multi-Retention MRAM", styles["thesis"]), Paragraph("M.Sc. thesis, Department of Computer Engineering, Amirkabir University of Technology · Supervisor: Dr. Hamed Farbeh", styles["muted"])]
story += [Paragraph("Problem", styles["label"]), Paragraph("IoT edge nodes can spend long periods in standby, where volatile SRAM continues to leak power. Non-volatile STT-MRAM avoids that standby leakage, but long retention requirements can increase write energy and latency. The work studies this trade-off together with retention loss, read disturbance, and early-write reliability.", styles["body"])]
story += [Paragraph("Proposed approach", styles["label"])]
for item in [
    "Use high-retention memory zones for persistent data and lower-retention zones for transient data, reducing write-energy cost where long retention is unnecessary.",
    "Route data blocks between zones according to access patterns and retention needs, without relying on complex pulse-width changes at the circuit layer.",
    "Track reliability risks across retention loss, read disturbance, and early writes to protect sensitive data.",
]:
    story.append(bullet(item))
story += [Paragraph("Evaluation", styles["label"]), Paragraph("A dual-stack flow combines gem5 full-system simulation with NVSim circuit and physical modeling. gem5 provides memory traces, hit/miss rates, and pipeline-stall timing; NVSim estimates switching current, read/write energy, leakage, and area. The combined analysis is used to assess power and performance. The thesis reports write-energy reduction toward the 200 fJ range.", styles["body"]), Spacer(1, 1), SectionHeading("Technical Skills")]
skill_rows = [
    ("Programming", "C and C++ (advanced); Python, Assembly, VHDL, HTML, and CSS (working knowledge)."),
    ("Embedded platforms", "ARM Cortex, NXP i.MX6, STM32, ESP/ESP32, AVR, Raspberry Pi; firmware and custom kernel builds."),
    ("Hardware &amp; design", "Altium Designer and PCB design; HSPICE; Vivado/Xilinx ISE; STM32CubeIDE; FPGA prototyping."),
    ("Architecture &amp; simulation", "Computer architecture, memory systems, gem5, NVSim, hardware/software co-design."),
    ("Software &amp; data", "Qt, Linux, Git, SQLite, SQL, JSON, Buildroot, and Yocto."),
    ("Protocols", "CAN/FDCAN, SPI, UART, I2C, socket programming, MQTT, and Wi-Fi."),
    ("Infrastructure", "Proxmox, MikroTik, Docker, SMB file sharing, and self-hosted services."),
]
skill_table = Table([[Paragraph(f"<b>{k}</b>", styles["label"]), Paragraph(v, styles["small"])] for k, v in skill_rows], colWidths=[38 * mm, 127 * mm], hAlign="LEFT")
skill_table.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), .45, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2), ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
story += [skill_table, Spacer(1, 3), SectionHeading("Relevant Coursework")]
course_rows = [
    ("Advanced Computer Architecture", "20 / 20"),
    ("Computer Systems Performance Evaluation", "19.7 / 20"),
    ("Memory Technologies", "19.43 / 20"),
    ("Dependable Systems Design", "17.97 / 20"),
    ("Distributed Systems", "17.36 / 20"),
    ("Advanced VLSI Design", "15.7 / 20"),
]
course_table = Table([[Paragraph(name, styles["small"]), Paragraph(f"<b>{grade}</b>", styles["date"])] for name, grade in course_rows], colWidths=[127 * mm, 38 * mm], hAlign="LEFT")
course_table.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), .4, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2), ("TOPPADDING", (0, 0), (-1, -1), 1.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.4)]))
story += [course_table, Spacer(1, 3), SectionHeading("Training &amp; Language"), Paragraph("<b>Training:</b> The Ultimate C++ Series (12 hours, 1403) · VHDL (30–40 hours, 1402) · PCB Design and ARM Development (FaraDars, 1401)<br/><b>English:</b> Intermediate", styles["small"])]

make_round_portrait()
doc.build(story)
print(OUTPUT)
