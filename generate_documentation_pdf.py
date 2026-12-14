"""
GC Studio CRM Documentation Generator
Produces a high-quality, beautifully formatted PDF specification document.
"""

import os
import sys

class PDFDocument:
    def __init__(self, output_path):
        self.output_path = output_path
        self.width = 595.28   # A4 width in points
        self.height = 841.89  # A4 height in points
        self.margin_left = 46.0
        self.margin_right = 46.0
        self.margin_top = 54.0
        self.margin_bottom = 54.0
        self.content_width = self.width - self.margin_left - self.margin_right
        
        self.pages = []
        self.current_stream = []
        self.current_y = self.height - self.margin_top
        self.page_number = 0
        
        # Colors
        self.COLOR_NAVY = (0.09, 0.16, 0.28)      # #172847 - Primary Dark
        self.COLOR_SLATE = (0.28, 0.35, 0.44)     # #475A70 - Secondary Text
        self.COLOR_LIGHT_BG = (0.96, 0.97, 0.98)  # #F5F7FA - Card Background
        self.COLOR_BORDER = (0.86, 0.89, 0.92)    # #DCE3EB - Borders
        self.COLOR_BLUE = (0.13, 0.43, 0.85)      # #216ED9 - Brand Accent
        self.COLOR_EMERALD = (0.08, 0.64, 0.36)   # #15A35C - Success Green
        self.COLOR_AMBER = (0.85, 0.55, 0.08)     # #D98C15 - Warning
        self.COLOR_DARK_TEXT = (0.12, 0.15, 0.18) # #1F262E - Body text
        self.COLOR_MUTED = (0.45, 0.52, 0.60)     # #738599 - Minor text
        self.COLOR_WHITE = (1.0, 1.0, 1.0)
        
        self.new_page()

    def new_page(self):
        if self.current_stream:
            self.pages.append(self.current_stream)
        self.current_stream = []
        self.page_number += 1
        self.current_y = self.height - self.margin_top

    def escape_text(self, text):
        text = text.replace('\\', '\\\\')
        text = text.replace('(', '\\(')
        text = text.replace(')', '\\)')
        # Replace common unicode symbols with standard ASCII equivalents
        text = text.replace('—', '--').replace('–', '-')
        text = text.replace('“', '"').replace('”', '"')
        text = text.replace('‘', "'").replace('’', "'")
        text = text.replace('•', '*').replace('…', '...')
        text = text.replace('→', '->').replace('←', '<-')
        text = text.replace('≥', '>=').replace('≤', '<=')
        text = text.replace('≈', '~')
        return text

    def check_space(self, required_height):
        if self.current_y - required_height < self.margin_bottom:
            self.new_page()

    def draw_rect(self, x, y, w, h, fill_color=None, stroke_color=None, line_width=1.0):
        s = ["q"]
        if fill_color:
            s.append(f"{fill_color[0]:.3f} {fill_color[1]:.3f} {fill_color[2]:.3f} rg")
        if stroke_color:
            s.append(f"{stroke_color[0]:.3f} {stroke_color[1]:.3f} {stroke_color[2]:.3f} RG")
            s.append(f"{line_width:.2f} w")
        s.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re")
        if fill_color and stroke_color:
            s.append("B")
        elif fill_color:
            s.append("f")
        elif stroke_color:
            s.append("S")
        s.append("Q")
        self.current_stream.append(" ".join(s))

    def draw_line(self, x1, y1, x2, y2, color, line_width=1.0):
        s = [
            "q",
            f"{color[0]:.3f} {color[1]:.3f} {color[2]:.3f} RG",
            f"{line_width:.2f} w",
            f"{x1:.2f} {y1:.2f} m",
            f"{x2:.2f} {y2:.2f} l",
            "S",
            "Q"
        ]
        self.current_stream.append(" ".join(s))

    def draw_text(self, text, x, y, font="F1", size=10, color=None):
        if color is None:
            color = self.COLOR_DARK_TEXT
        safe_text = self.escape_text(text)
        s = [
            "BT",
            f"/{font} {size:.2f} Tf",
            f"{color[0]:.3f} {color[1]:.3f} {color[2]:.3f} rg",
            f"1 0 0 1 {x:.2f} {y:.2f} Tm",
            f"({safe_text}) Tj",
            "ET"
        ]
        self.current_stream.append(" ".join(s))

    def wrap_text(self, text, max_width, font_size=10, is_bold=False):
        # Approximate char width for Helvetica: ~0.52 for normal, ~0.57 for bold
        char_w = font_size * (0.57 if is_bold else 0.52)
        max_chars = max(1, int(max_width / char_w))
        
        words = text.split(' ')
        lines = []
        cur_line = []
        cur_len = 0
        
        for word in words:
            word_len = len(word)
            if cur_len + word_len + (1 if cur_line else 0) <= max_chars:
                cur_line.append(word)
                cur_len += word_len + (1 if cur_line else 0)
            else:
                if cur_line:
                    lines.append(" ".join(cur_line))
                cur_line = [word]
                cur_len = word_len
        if cur_line:
            lines.append(" ".join(cur_line))
        return lines

    def add_cover_header(self, title, subtitle, meta_info):
        # Top banner background card
        banner_h = 135
        self.draw_rect(self.margin_left, self.current_y - banner_h, self.content_width, banner_h, 
                       fill_color=self.COLOR_NAVY)
        
        # Decorative left accent bar
        self.draw_rect(self.margin_left, self.current_y - banner_h, 6, banner_h, 
                       fill_color=self.COLOR_BLUE)
        
        # Pill badge
        pill_x = self.margin_left + 22
        pill_y = self.current_y - 30
        self.draw_rect(pill_x, pill_y, 175, 18, fill_color=(0.18, 0.28, 0.44))
        self.draw_text("ENTERPRISE CRM ARCHITECTURE", pill_x + 8, pill_y + 4.5, font="F2", size=8, color=self.COLOR_WHITE)
        
        # Main Title
        self.draw_text(title, self.margin_left + 22, self.current_y - 64, font="F2", size=22, color=self.COLOR_WHITE)
        
        # Subtitle
        self.draw_text(subtitle, self.margin_left + 22, self.current_y - 84, font="F1", size=11, color=(0.80, 0.86, 0.94))
        
        # Metadata row inside banner
        meta_y = self.current_y - 118
        self.draw_line(self.margin_left + 22, meta_y + 14, self.margin_left + self.content_width - 22, meta_y + 14, (0.25, 0.35, 0.50), 0.75)
        
        offset_x = self.margin_left + 22
        for key, val in meta_info:
            self.draw_text(f"{key}: ", offset_x, meta_y, font="F2", size=8.5, color=(0.65, 0.75, 0.88))
            offset_x += len(key) * 5.2 + 10
            self.draw_text(val, offset_x, meta_y, font="F1", size=8.5, color=self.COLOR_WHITE)
            offset_x += len(val) * 4.8 + 22
            
        self.current_y -= (banner_h + 20)

    def add_heading_1(self, text):
        self.check_space(50)
        self.current_y -= 12
        # Section title background banner
        h_height = 24
        self.draw_rect(self.margin_left, self.current_y - h_height, self.content_width, h_height, fill_color=self.COLOR_LIGHT_BG)
        self.draw_rect(self.margin_left, self.current_y - h_height, 4, h_height, fill_color=self.COLOR_BLUE)
        self.draw_text(text, self.margin_left + 12, self.current_y - 17, font="F2", size=13, color=self.COLOR_NAVY)
        self.current_y -= (h_height + 12)

    def add_heading_2(self, text):
        self.check_space(35)
        self.current_y -= 6
        self.draw_text(text, self.margin_left, self.current_y - 12, font="F2", size=11, color=self.COLOR_NAVY)
        self.draw_line(self.margin_left, self.current_y - 15, self.margin_left + self.content_width, self.current_y - 15, self.COLOR_BORDER, 0.75)
        self.current_y -= 24

    def add_heading_3(self, text):
        self.check_space(25)
        self.current_y -= 4
        self.draw_text(text, self.margin_left, self.current_y - 10, font="F2", size=9.5, color=self.COLOR_SLATE)
        self.current_y -= 18

    def add_paragraph(self, text, size=9.5, color=None, space_after=8):
        lines = self.wrap_text(text, self.content_width, font_size=size)
        line_height = size * 1.38
        self.check_space(len(lines) * line_height + space_after)
        
        for line in lines:
            self.draw_text(line, self.margin_left, self.current_y - size, font="F1", size=size, color=color or self.COLOR_DARK_TEXT)
            self.current_y -= line_height
        self.current_y -= space_after

    def add_bullet(self, title, desc, size=9.0):
        full_w = self.content_width - 18
        lines = self.wrap_text(desc, full_w - (len(title) * 5.2 if title else 0), font_size=size)
        line_h = size * 1.36
        needed_h = max(1, len(lines)) * line_h + 4
        self.check_space(needed_h)
        
        # Small colored square bullet
        bullet_y = self.current_y - 8
        self.draw_rect(self.margin_left + 4, bullet_y, 4, 4, fill_color=self.COLOR_BLUE)
        
        cur_x = self.margin_left + 16
        if title:
            self.draw_text(title + ": ", cur_x, self.current_y - size, font="F2", size=size, color=self.COLOR_NAVY)
            cur_x += len(title) * 5.2 + 8
            
        for i, line in enumerate(lines):
            draw_x = cur_x if i == 0 else (self.margin_left + 16)
            self.draw_text(line, draw_x, self.current_y - size, font="F1", size=size, color=self.COLOR_DARK_TEXT)
            self.current_y -= line_h
        self.current_y -= 3

    def add_callout(self, text, title=None, theme="blue"):
        color_map = {
            "blue": (self.COLOR_BLUE, (0.94, 0.97, 1.0)),
            "emerald": (self.COLOR_EMERALD, (0.93, 0.98, 0.95)),
            "amber": (self.COLOR_AMBER, (0.99, 0.97, 0.92))
        }
        accent, bg = color_map.get(theme, color_map["blue"])
        
        lines = self.wrap_text(text, self.content_width - 24, font_size=8.5)
        box_h = len(lines) * 12 + (20 if title else 14)
        self.check_space(box_h + 10)
        
        box_y = self.current_y - box_h
        self.draw_rect(self.margin_left, box_y, self.content_width, box_h, fill_color=bg, stroke_color=self.COLOR_BORDER, line_width=0.5)
        self.draw_rect(self.margin_left, box_y, 4, box_h, fill_color=accent)
        
        text_y = self.current_y - 14
        if title:
            self.draw_text(title, self.margin_left + 14, text_y, font="F2", size=9, color=accent)
            text_y -= 14
            
        for line in lines:
            self.draw_text(line, self.margin_left + 14, text_y, font="F1", size=8.5, color=self.COLOR_DARK_TEXT)
            text_y -= 12
            
        self.current_y -= (box_h + 10)

    def add_table(self, headers, rows, col_widths, alignments=None):
        col_w_pts = [w * (self.content_width / sum(col_widths)) for w in col_widths]
        header_h = 20
        self.check_space(header_h + 30)
        
        # Header Row
        h_y = self.current_y - header_h
        self.draw_rect(self.margin_left, h_y, self.content_width, header_h, fill_color=self.COLOR_NAVY)
        
        cur_x = self.margin_left
        for i, h in enumerate(headers):
            self.draw_text(h, cur_x + 6, h_y + 5.5, font="F2", size=8.5, color=self.COLOR_WHITE)
            cur_x += col_w_pts[i]
        self.current_y -= header_h
        
        # Data Rows
        for r_idx, row in enumerate(rows):
            # Calculate row height based on cell text wrapping
            cell_lines_list = []
            for i, cell in enumerate(row):
                lines = self.wrap_text(str(cell), col_w_pts[i] - 10, font_size=8.0)
                cell_lines_list.append(lines)
            max_lines = max(1, max(len(l) for l in cell_lines_list))
            row_h = max_lines * 10.5 + 8
            
            self.check_space(row_h)
            r_y = self.current_y - row_h
            
            bg_col = (0.97, 0.98, 0.99) if r_idx % 2 == 1 else self.COLOR_WHITE
            self.draw_rect(self.margin_left, r_y, self.content_width, row_h, fill_color=bg_col, stroke_color=self.COLOR_BORDER, line_width=0.5)
            
            cur_x = self.margin_left
            for i, cell_lines in enumerate(cell_lines_list):
                line_y = r_y + row_h - 11
                is_first_col = (i == 0)
                font_used = "F2" if is_first_col else "F1"
                text_col = self.COLOR_NAVY if is_first_col else self.COLOR_DARK_TEXT
                
                for line in cell_lines:
                    self.draw_text(line, cur_x + 6, line_y, font=font_used, size=8.0, color=text_col)
                    line_y -= 10.5
                cur_x += col_w_pts[i]
            self.current_y -= row_h
            
        self.current_y -= 10

    def add_page_break(self):
        self.new_page()

    def finalize(self):
        # Save last page
        if self.current_stream:
            self.pages.append(self.current_stream)
        total_pages = len(self.pages)
        
        # Add Header & Footer to each page
        for p_idx, page_cmds in enumerate(self.pages):
            header_footer_cmds = []
            page_num_str = f"Page {p_idx + 1} of {total_pages}"
            
            # Header (pages after cover / first page)
            if p_idx > 0:
                header_y = self.height - self.margin_top + 16
                header_footer_cmds.append("q")
                header_footer_cmds.append(f"{self.COLOR_BORDER[0]:.3f} {self.COLOR_BORDER[1]:.3f} {self.COLOR_BORDER[2]:.3f} RG 0.5 w")
                header_footer_cmds.append(f"{self.margin_left:.2f} {header_y - 4:.2f} m {self.margin_left + self.content_width:.2f} {header_y - 4:.2f} l S")
                header_footer_cmds.append("Q")
                
                safe_title = self.escape_text("GC STUDIO CRM  --  SYSTEM ARCHITECTURE & TECHNICAL SPECIFICATION")
                header_footer_cmds.append(f"BT /F2 7.5 Tf {self.COLOR_MUTED[0]:.3f} {self.COLOR_MUTED[1]:.3f} {self.COLOR_MUTED[2]:.3f} rg 1 0 0 1 {self.margin_left:.2f} {header_y:.2f} Tm ({safe_title}) Tj ET")
                header_footer_cmds.append(f"BT /F1 7.5 Tf {self.COLOR_MUTED[0]:.3f} {self.COLOR_MUTED[1]:.3f} {self.COLOR_MUTED[2]:.3f} rg 1 0 0 1 {self.margin_left + self.content_width - 80:.2f} {header_y:.2f} Tm (CONFIDENTIAL) Tj ET")
            
            # Footer (all pages)
            footer_y = self.margin_bottom - 22
            header_footer_cmds.append("q")
            header_footer_cmds.append(f"{self.COLOR_BORDER[0]:.3f} {self.COLOR_BORDER[1]:.3f} {self.COLOR_BORDER[2]:.3f} RG 0.5 w")
            header_footer_cmds.append(f"{self.margin_left:.2f} {footer_y + 12:.2f} m {self.margin_left + self.content_width:.2f} {footer_y + 12:.2f} l S")
            header_footer_cmds.append("Q")
            
            footer_left = self.escape_text("GC Studio CRM  *  Multi-Tenant Agency & Client Portal  *  V1.0 Roadmap")
            header_footer_cmds.append(f"BT /F1 7.5 Tf {self.COLOR_MUTED[0]:.3f} {self.COLOR_MUTED[1]:.3f} {self.COLOR_MUTED[2]:.3f} rg 1 0 0 1 {self.margin_left:.2f} {footer_y:.2f} Tm ({footer_left}) Tj ET")
            header_footer_cmds.append(f"BT /F2 7.5 Tf {self.COLOR_NAVY[0]:.3f} {self.COLOR_NAVY[1]:.3f} {self.COLOR_NAVY[2]:.3f} rg 1 0 0 1 {self.margin_left + self.content_width - 60:.2f} {footer_y:.2f} Tm ({page_num_str}) Tj ET")
            
            # Prepend header/footer
            page_cmds.extend(header_footer_cmds)

        # Build PDF binary structure
        objects = []
        
        # 1: Catalog
        objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
        
        # 2: Pages container
        kids_str = " ".join([f"{3 + i * 2} 0 R" for i in range(total_pages)])
        objects.append(f"<< /Type /Pages /Kids [{kids_str}] /Count {total_pages} >>".encode('ascii'))
        
        # Font objects
        # Font index:
        # F1 = Helvetica
        # F2 = Helvetica-Bold
        # F3 = Helvetica-Oblique
        # F4 = Courier
        font_obj_start = 3 + total_pages * 2
        font_defs = [
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>"
        ]
        
        fonts_dict = f"<< /F1 {font_obj_start} 0 R /F2 {font_obj_start + 1} 0 R /F3 {font_obj_start + 2} 0 R /F4 {font_obj_start + 3} 0 R >>"
        
        # For each page: Page object + Stream object
        for i in range(total_pages):
            content_obj_id = 4 + i * 2
            page_obj = f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.width:.2f} {self.height:.2f}] /Resources << /Font {fonts_dict} >> /Contents {content_obj_id} 0 R >>".encode('ascii')
            objects.append(page_obj)
            
            stream_body = "\n".join(self.pages[i]).encode('latin1')
            stream_obj = f"<< /Length {len(stream_body)} >>\nstream\n".encode('ascii') + stream_body + b"\nendstream"
            objects.append(stream_obj)
            
        for f in font_defs:
            objects.append(f)
            
        # Assemble PDF file with correct byte offsets
        pdf_out = bytearray()
        pdf_out.extend(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        
        xref_offsets = []
        for i, obj in enumerate(objects):
            xref_offsets.append(len(pdf_out))
            obj_num = i + 1
            pdf_out.extend(f"{obj_num} 0 obj\n".encode('ascii'))
            pdf_out.extend(obj)
            pdf_out.extend(b"\nendobj\n")
            
        xref_start = len(pdf_out)
        total_objs = len(objects) + 1
        pdf_out.extend(f"xref\n0 {total_objs}\n".encode('ascii'))
        pdf_out.extend(b"0000000000 65535 f \n")
        for offset in xref_offsets:
            pdf_out.extend(f"{offset:010d} 00000 n \n".encode('ascii'))
            
        pdf_out.extend(f"trailer\n<< /Size {total_objs} /Root 1 0 R >>\nstartxref\n{xref_start}\n%%EOF\n".encode('ascii'))
        
        with open(self.output_path, "wb") as f:
            f.write(pdf_out)
        print(f"Successfully generated PDF ({total_pages} pages) at: {self.output_path}")

def build_gc_studio_crm_pdf(pdf_path):
    doc = PDFDocument(pdf_path)
    
    # ----------------------------------------------------
    # COVER / HEADER
    # ----------------------------------------------------
    doc.add_cover_header(
        title="GC STUDIO CRM",
        subtitle="Complete Technical Architecture, Current Progress & System Roadmap",
        meta_info=[
            ("Version", "1.0-RC"),
            ("Status", "In Development"),
            ("Date", "November 2026"),
            ("Engine", "Node.js / Express / MySQL / Flutter")
        ]
    )
    
    # ----------------------------------------------------
    # SECTION 1: EXECUTIVE SUMMARY & SYSTEM OVERVIEW
    # ----------------------------------------------------
    doc.add_heading_1("1. Executive Summary & Product Architecture")
    doc.add_paragraph(
        "GC Studio CRM is an enterprise-grade customer relationship management platform engineered specifically for digital marketing agencies, growth studios, and their client organizations. The software addresses the universal operational divide between agency media buying and client sales operations by centralizing multi-channel ad attribution, sales pipeline stages, daily follow-ups, and lead governance within a unified multi-tenant architecture."
    )
    doc.add_callout(
        "The Core Objective: Enable marketing agencies to launch and track performance campaigns across multiple business clients while giving each client's internal sales team dedicated tools to respond instantly to leads, log call activities, schedule follow-ups, and attribute revenue directly back to campaigns.",
        title="OPERATIONAL PHILOSOPHY",
        theme="blue"
    )
    
    doc.add_heading_2("Dual-Portal Architecture")
    doc.add_paragraph("The application operates on a strict dual-portal operational model:")
    doc.add_bullet(
        "Agency Portal (Master Administration)",
        "Used by Agency Admins and Account Managers to onboard new businesses, configure client accounts, spin up marketing campaigns across platforms (Meta Ads, Google, TikTok), inspect global lead pipelines, and monitor agency-wide conversion benchmarks."
    )
    doc.add_bullet(
        "Client Portal (Sales & Operational Execution)",
        "Used by Client Managers and Sales Representatives (Employees). Sales managers assign incoming campaign leads to available reps. Representatives work their daily queue, log notes, schedule follow-ups, and transition lead stages from New through Won/Lost."
    )
    
    # ----------------------------------------------------
    # SECTION 2: SYSTEM ARCHITECTURE & TECH STACK
    # ----------------------------------------------------
    doc.add_heading_1("2. System Architecture & Technology Stack")
    doc.add_paragraph(
        "The CRM uses an asynchronous REST API backend connected to a relational MySQL cluster, paired with a compiled, reactive Flutter client targeting Web, Desktop, and Mobile environments."
    )
    
    tech_stack_headers = ["Layer", "Technology", "Role & Key Packages", "Architectural Responsibility"]
    tech_stack_rows = [
        ["Backend Runtime", "Node.js (v24.x)", "ES Modules, Express.js (v5.x)", "REST API controllers, business logic, transaction handling."],
        ["Database", "MySQL 8.0 Engine", "mysql2/promise connection pool", "ACID transactions, foreign key cascades, relational schemas."],
        ["Security & Auth", "JWT + Bcrypt", "jsonwebtoken, bcrypt (10 rounds)", "Dual user authentication, stateless 7-day tokens, salted hashes."],
        ["Frontend UI", "Flutter SDK (v3.8+)", "Material 3, Google Fonts", "Cross-platform client interface with desktop-ready sidebars."],
        ["State Layer", "Provider (v6.1.x)", "ChangeNotifier, MultiProvider", "Decoupled state management, reactive view updates."],
        ["Network Layer", "Dio Client (v5.10.x)", "AuthInterceptor, ApiException", "Automated Bearer token injection, centralized error handling."],
        ["Routing", "GoRouter (v17.3.x)", "ShellRoute, declarative paths", "Authenticated route guards, nested sidebar shells, deep linking."],
        ["Visuals / Charts", "fl_chart (v1.2.x)", "Custom PieChart / Donut", "Live pipeline distribution, sales status charts."]
    ]
    doc.add_table(tech_stack_headers, tech_stack_rows, [85, 95, 125, 200])

    # ----------------------------------------------------
    # SECTION 3: DATABASE SCHEMA & ENTITY RELATIONSHIPS
    # ----------------------------------------------------
    doc.add_heading_1("3. Database Schema & Data Dictionary")
    doc.add_paragraph(
        "The relational data model consists of 8 normalized tables maintaining strict referential integrity. All foreign keys enforce cascade or strict restrict rules to prevent orphan records."
    )
    
    db_headers = ["Table Name", "Primary Key", "Foreign Keys", "Key Fields & Enums", "Operational Scope"]
    db_rows = [
        ["agency_users", "user_id", "None", "user_name, email (UK), passwords, role (admin/manager), status", "Agency staff managing multiple clients."],
        ["clients", "client_id", "None", "client_name, business_type, email (UK), phone, status (active/inactive/suspended)", "Subscribed client businesses."],
        ["employees", "employee_id", "client_id -> clients", "employee_name, email (UK), role (manager/employee), is_primary_contact", "Sales managers and reps belonging to a client."],
        ["campaign", "campaign_id", "client_id -> clients", "campaign_name, campaign_type, platform, budget, dates, status", "Ad campaigns launched for a specific client."],
        ["leads", "lead_id", "client_id, campaign_id", "lead_name, phone, email, lead_status (8 states), interested_service", "Prospects captured from campaigns or manually."],
        ["lead_assign", "assign_id", "lead_id, employee_id", "assign_at, unassign_at (NULL = active assignment)", "Historical and current lead assignments to reps."],
        ["lead_notes", "note_id", "lead_id, employee_id", "note (text), created_at", "Chronological call logs and updates by reps."],
        ["follow_up", "follow_id", "lead_id, employee_id", "follow_up_date, follow_up_status (pending/completed/cancelled), task", "Scheduled reminders and tasks for sales reps."]
    ]
    doc.add_table(db_headers, db_rows, [80, 65, 95, 145, 120])
    
    doc.add_heading_2("Lead Lifecycle Status Funnel")
    doc.add_paragraph("Leads move through 8 distinct workflow stages from capture to closure:")
    doc.add_bullet("1. new", "Freshly ingested lead awaiting manager review and staff assignment.")
    doc.add_bullet("2. assigned", "Assigned to an active sales representative via lead_assign record.")
    doc.add_bullet("3. contacted", "First outreach initiated via phone, WhatsApp, or email.")
    doc.add_bullet("4. qualified", "Prospect verified to have genuine intent and adequate budget.")
    doc.add_bullet("5. proposal_sent", "Formal quote, pitch deck, or service contract delivered.")
    doc.add_bullet("6. negotiation", "Active price, timeline, or scope discussions in progress.")
    doc.add_bullet("7. won", "Deal closed successfully; converted to paying revenue.")
    doc.add_bullet("8. lost", "Disqualified, competitor chosen, or unresponsive (reasons logged in notes).")

    # ----------------------------------------------------
    # SECTION 4: CURRENT PROGRESS (COMPLETED MODULES)
    # ----------------------------------------------------
    doc.add_page_break()
    doc.add_heading_1("4. Current Progress & Completed Modules")
    doc.add_paragraph(
        "A detailed audit of the current codebase reveals robust backend foundations with approximately 65% of backend services and 45% of frontend client views fully realized."
    )
    
    doc.add_heading_2("4.1 Backend Implementation Matrix")
    backend_headers = ["Module", "HTTP Methods & Routes", "Security & Guards", "Completed Capabilities"]
    backend_rows = [
        ["Authentication", "POST /auth/employee/login\nPOST /auth/agency/login", "Public routes,\nBcrypt password compare", "Validates active status in DB, signs 7-day JWT with role, clientId, and employeeId/userId."],
        ["Clients", "POST /clients/create\nPATCH /clients/update/:id\nPATCH /clients/status/:id\nGET /clients/info/:id\nGET /clients/view", "verifyToken,\nallowRole('admin', 'manager')", "Atomic transaction creates client + initial manager with auto-generated temporary password; status toggling; lead listings."],
        ["Campaigns", "POST /campaigns/create\nPATCH /campaigns/status/:id\nPATCH /campaigns/end-date/:id\nPATCH /campaigns/update/:id\nGET /campaigns/view\nGET /campaigns/info/:id\nGET /campaigns/leads/:id\nGET /campaigns/stats\nDELETE /campaigns/delete/:id", "verifyToken,\nallowRole('admin', 'manager')", "Full lifecycle management; client scoping; lead performance breakdown (won, lost, new, in-progress leads); deletion guards when leads exist."],
        ["Leads", "POST /leads/create\nGET /leads/viewLeads\nGET /leads/info/:id\nPATCH /leads/status/:id\nPATCH /leads/update/:id\nPATCH /leads/assign/:id\nGET /leads/count", "verifyToken,\nallowRole('manager', 'employee')", "Role-scoped lead fetching (managers see all client leads; reps see assigned leads); search & status filtering; assignment history tracking; status distribution."],
        ["Follow-ups", "POST /follow/create/:leadId\nPATCH /follow/status/:followId\nPATCH /follow/update/:followId\nGET /follow/view", "verifyToken,\nallowRole('employee')", "Enforces assignment verification; daily task scheduling; status transitions (pending, completed, cancelled); filters for today, upcoming, and overdue."],
        ["Notes", "POST /notes/create/:leadId\nGET /notes/view/:leadId\nGET /notes/latest/:leadId\nPATCH /notes/update/:noteId", "verifyToken,\nallowRole('employee')", "Rep assignment check; chronological note logging; latest note extraction for quick dashboard cards; note updates."]
    ]
    doc.add_table(backend_headers, backend_rows, [75, 140, 105, 185])

    doc.add_heading_2("4.2 Frontend Implementation Status")
    doc.add_paragraph("The Flutter client application features a robust core infrastructure with partial feature coverage:")
    doc.add_bullet("Network & Interceptors", "DioClient configured with AuthInterceptor that extracts JWT from StorageService and handles 401 token expiry gracefully.", size=8.5)
    doc.add_bullet("Storage Service", "SharedPreferences wrapper persisting tokens, user roles, user names, employee IDs, client IDs, and user types.", size=8.5)
    doc.add_bullet("Client Shell & Navigation", "Responsive ClientShell with animated collapsible sidebar, user profile icon, and route highlighting using GoRouter.", size=8.5)
    doc.add_bullet("Authentication UI", "Login screen with validation, dual role login dispatch, and splash screen auto-routing based on saved credentials.", size=8.5)
    doc.add_bullet("Client Dashboard Screen", "Interactive lead status donut chart using fl_chart, today's urgent follow-ups card, and quick-action navigation tiles.", size=8.5)
    doc.add_bullet("Leads Management Views", "SearchSection with keyword debouncing, status dropdowns, leads list tiles, and rich LeadInfo view with primary details.", size=8.5)
    doc.add_bullet("Follow-ups & Notes Views", "Upcoming and today follow-up views, Add Follow-up dialog with date picker, NotesCard widget, and AddNote form.", size=8.5)

    # ----------------------------------------------------
    # SECTION 5: RBAC PERMISSIONS MATRIX
    # ----------------------------------------------------
    doc.add_heading_1("5. Role-Based Access Control (RBAC) Matrix")
    doc.add_paragraph("The platform enforces multi-layered authorization both at the API middleware level and in frontend UI component rendering:")
    
    rbac_headers = ["Permission / Action", "Agency Admin", "Agency Mgr", "Client Mgr", "Sales Rep"]
    rbac_rows = [
        ["Access Agency Portal Dashboard", "Full", "Full", "No Access", "No Access"],
        ["Create & Onboard New Clients", "Yes", "Yes", "No", "No"],
        ["Suspend / Reactivate Client Business", "Yes", "No", "No", "No"],
        ["Create & Edit Ad Campaigns", "All Clients", "All Clients", "Own Client Only", "View Only"],
        ["View Leads List", "All Clients", "All Clients", "Own Client All", "Assigned Only"],
        ["Assign Leads to Sales Representatives", "Yes", "Yes", "Yes (Own Staff)", "No"],
        ["Update Lead Status (e.g. Won/Lost)", "Yes", "Yes", "Yes", "Assigned Only"],
        ["Create Follow-up Reminders", "Yes", "Yes", "Yes", "Assigned Only"],
        ["Log Activity Notes", "Yes", "Yes", "Yes", "Assigned Only"],
        ["Manage Client Sales Staff (Add/Remove)", "Yes", "Yes", "Yes (Own Staff)", "No"]
    ]
    doc.add_table(rbac_headers, rbac_rows, [165, 85, 85, 85, 85])

    # ----------------------------------------------------
    # SECTION 6: REMAINING PARTS & ROADMAP
    # ----------------------------------------------------
    doc.add_page_break()
    doc.add_heading_1("6. Remaining Parts & Development Roadmap")
    doc.add_paragraph(
        "To bring the CRM from its current state to a complete, production-ready enterprise release, the remaining development work is organized into three sequential phases:"
    )
    
    doc.add_heading_2("Phase 1: Complete Client Portal (Target: Immediate Sprint)")
    doc.add_bullet(
        "Campaigns UI Screen",
        "Replace placeholder in frontend/lib/features/campaigns/campaign.dart. Implement CampaignService and CampaignProvider connected to backend /campaigns/view. Build visual campaign cards displaying platform badges, spend, duration, and conversion counters. Add 'Create Campaign' modal dialog for managers."
    )
    doc.add_bullet(
        "Lead Creation & Assignment UI",
        "Wire the submit button in add_leads.dart to LeadProvider.createLead. Add status transition dropdown in lead_info.dart. Add Employee Assignment modal dialog for managers calling PATCH /leads/assign/:leadId."
    )
    doc.add_bullet(
        "Follow-up Status Actions",
        "Add quick-completion and cancellation action buttons directly inside my_followup.dart calling PATCH /follow/status/:followId."
    )
    doc.add_bullet(
        "Team & Employee Management",
        "Build the empty frontend/lib/features/employees/ directory. Add client employee listing, 'Add Sales Rep' modal, and activation/deactivation controls."
    )
    doc.add_bullet(
        "Profile & Settings Implementation",
        "Replace placeholders in profile.dart and settings.dart with user details, business configuration, change password form, and clean logout logic."
    )
    
    doc.add_heading_2("Phase 2: Agency Portal Development (Target: Next Sprint)")
    doc.add_bullet(
        "Agency Navigation Shell",
        "Build an AgencyShell with navigation to Global Dashboard, Client Accounts Directory, Cross-Client Campaigns, and Agency Staff."
    )
    doc.add_bullet(
        "Agency Analytics Dashboard",
        "Replace placeholder in agency_dashboard.dart with aggregate KPIs: Total Active Clients, Active Ad Campaigns, Global Leads Processed, Agency Ad Spend, and Overall Won Conversion Rate."
    )
    doc.add_bullet(
        "Client Onboarding UI",
        "Full client directory view with search/filter by business type and status. Include multi-step modal to create client business profile and provision manager account."
    )

    doc.add_heading_2("Phase 3: Integrations & Lead Automation (Target: Production Release)")
    doc.add_bullet(
        "Meta Ads Webhook Integration",
        "Flesh out placeholder metaLeadService in backend/modules/leads/lead.service.js. Add GET /leads/webhook/meta for Facebook verification and POST /leads/webhook/meta to ingest leads in real-time from Meta Lead Ads."
    )
    doc.add_bullet(
        "Automated Notifications",
        "Implement in-app alerts and email/WhatsApp reminders for sales reps when follow-up deadlines approach or new leads are assigned."
    )
    doc.add_bullet(
        "Data Export & Reporting",
        "Export pipeline data to CSV/Excel and generate monthly PDF performance reports for clients."
    )

    # ----------------------------------------------------
    # SECTION 7: API REFERENCE TABLE & DEV GUIDE
    # ----------------------------------------------------
    doc.add_heading_1("7. Developer Quick Reference & API Catalog")
    doc.add_paragraph("Complete catalog of mounted endpoints across all active modules:")
    
    api_headers = ["Endpoint", "Method", "Auth Required", "Description"]
    api_rows = [
        ["/auth/employee/login", "POST", "No", "Authenticates client managers and sales representatives."],
        ["/auth/agency/login", "POST", "No", "Authenticates agency administrators and managers."],
        ["/clients/create", "POST", "verifyToken (admin/manager)", "Onboards client business + provisions initial manager."],
        ["/clients/view", "GET", "verifyToken", "Lists all clients with business type and status."],
        ["/clients/info/:clientId", "GET", "verifyToken", "Fetches detailed client company profile."],
        ["/clients/status/:clientId", "PATCH", "verifyToken (admin/manager)", "Toggles client status: active, inactive, suspended."],
        ["/campaigns/create", "POST", "verifyToken (admin/manager)", "Creates ad campaign with budget, platform, and date bounds."],
        ["/campaigns/view", "GET", "verifyToken", "Lists campaigns with lead counts and filter options."],
        ["/campaigns/info/:id", "GET", "verifyToken", "Campaign details with breakdown of won/lost/new leads."],
        ["/campaigns/status/:id", "PATCH", "verifyToken (admin/manager)", "Sets campaign status to active or inactive."],
        ["/campaigns/end-date/:id", "PATCH", "verifyToken (admin/manager)", "Extends or adjusts campaign end date."],
        ["/campaigns/delete/:id", "DELETE", "verifyToken (admin/manager)", "Safely deletes campaign if zero leads are attached."],
        ["/leads/create", "POST", "verifyToken", "Manually adds lead prospect to a client campaign."],
        ["/leads/viewLeads", "GET", "verifyToken", "Returns role-filtered leads list with search and status."],
        ["/leads/info/:leadId", "GET", "verifyToken", "Returns complete lead profile with assign history."],
        ["/leads/status/:leadId", "PATCH", "verifyToken (employee)", "Updates lead funnel status (new -> won/lost)."],
        ["/leads/assign/:leadId", "PATCH", "verifyToken (manager)", "Assigns or reassigns lead to sales representative."],
        ["/leads/count", "GET", "verifyToken", "Returns count breakdown by status for donut chart."],
        ["/follow/create/:leadId", "POST", "verifyToken (employee)", "Schedules follow-up reminder for assigned rep."],
        ["/follow/view", "GET", "verifyToken", "Fetches follow-ups filtered by date (today/upcoming/all)."],
        ["/follow/status/:id", "PATCH", "verifyToken (employee)", "Marks follow-up as pending, completed, or cancelled."],
        ["/notes/create/:leadId", "POST", "verifyToken (employee)", "Logs activity note on assigned lead prospect."],
        ["/notes/view/:leadId", "GET", "verifyToken", "Fetches chronological notes timeline for a lead."]
    ]
    doc.add_table(api_headers, api_rows, [140, 50, 110, 205])
    
    doc.add_callout(
        "Local Development Startup:\n"
        "1. Backend: cd backend && npm run dev (Runs Express on port 3000 with nodemon)\n"
        "2. Frontend: cd frontend && flutter run -d chrome (Runs Flutter Web with hot reload)\n"
        "3. Database: Import database/gc_studio.sql into local MySQL server listening on port 3306.",
        title="DEVELOPER QUICKSTART",
        theme="emerald"
    )

    doc.finalize()

if __name__ == "__main__":
    out_file = os.path.join(os.path.dirname(__file__), "GC_Studio_CRM_Documentation.pdf")
    build_gc_studio_crm_pdf(out_file)

