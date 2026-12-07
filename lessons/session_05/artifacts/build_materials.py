"""Build Session 05 PowerPoint, presentation PDF, and printable handouts.

Run: python lessons/session_05/artifacts/build_materials.py
Requires the existing python-pptx, Pillow, WeasyPrint, markdown-it-py and
Pygments packages used by the other training publication builders.
"""

from html import escape
from pathlib import Path
import sys
from urllib.parse import quote, unquote, urlsplit

from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt
from weasyprint import HTML

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
sys.path.insert(0, str(ROOT.parent))
from build_pdfs import CSS, make_markdown

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
INK, TEAL, PAPER, WHITE = "183441", "087F8C", "F5F8FA", "FFFFFF"
REPO_URL = "https://github.com/Coding-Forge/FabricGovTraining/blob/main/"
TITLE = "Shortcuts, Mirroring and Direct Lake"
STEM = "session_05_shortcuts_mirroring_direct_lake"


def slide(title, points=(), source="", notes="", image=None, caption=""):
    return {
        "title": title, "points": points, "source": source, "notes": notes,
        "image": image, "caption": caption,
    }


def slide_plan():
    return [
        slide(TITLE, [
            "SESSION 05 / THREE-HOUR WORKSHOP",
            "Reference or replicate business data, then serve trusted measures.",
            "Core lessons and practice: 180 minutes including break and Q&A.",
            "AdventureWorks is a separate 45-60 minute optional follow-up.",
        ], "README.md", "Open with the business decision, not a feature tour. Confirm the actual booking and delivery mode; no date is assumed."),
        slide("Our three-hour learning path", [
            "0-10: Opening, business scenario and delivery mode",
            "10-45: Shortcuts / 45-80: Mirroring",
            "80-90: Full ten-minute break",
            "90-160: Direct Lake semantic-model deep dive",
            "160-180: Protected Q&A and owned follow-ups",
        ], "delivery_guide.md", "Practice is included: 15 minutes shortcuts, 15 mirroring, 25 modeling. Protect Q&A rather than extending unfinished labs."),
        slide("The business decision", [
            "Reference: keep data in its existing storage location.",
            "Replicate: maintain an analytical copy of supported database changes.",
            "Copy: load an independent destination on an explicit cadence.",
            "All three still need ownership, access and freshness evidence.",
        ], "01_shortcuts.md", "Ask when source dependency, independent retention or required transformation changes the choice. Metadata mirroring is not database replication."),
        slide("One small scenario, inspectable results", [
            "Baseline: six orders / amount 700.",
            "North: three orders / 420. South: three orders / 280.",
            "Correct O102 from 200 to 220: six orders / 720.",
            "Final: six orders / 730 after insert and delete.",
            "CSV snapshots are expected states, not proof of Fabric execution.",
        ], "artifacts/scenario.md", "Final North is 440 and South is 290. Use the answer key after predictions; do not append the snapshots together."),
        slide("Evidence before execution", [
            "Record live participant work, demonstration, prepared evidence or design mode.",
            "Verify actual Government cloud, source, identity, network and capacity.",
            "Use a rehearsed execution card and a bounded stop time.",
            "Never broaden access or modify shared sources to rescue a demo.",
        ], "prerequisites.md", "Capability status and delivery mode are different fields. Read-only reference and worksheet exercises remain valid when a live path is blocked."),
        slide("Shortcuts: reference, not independent retention", [
            "A shortcut points to an existing storage target.",
            "Moving, deleting or denying access to the target can break the route.",
            "Removing a shortcut does not delete its target.",
            "Caching, metadata and downstream models can affect observed freshness.",
        ], "01_shortcuts.md", "Draw source target path -> training shortcut path -> intended reader. Do not demonstrate deletion against a shared target."),
        slide("Files are not automatically analytical tables", [
            "A Files shortcut provides file access.",
            "Table consumers need a supported table representation.",
            "A CSV shortcut does not turn CSV into a Delta table.",
            "Check the selected Tables/Files behavior in the actual tenant.",
        ], "01_shortcuts.md", "Avoid asserting commercial shortcut combinations work in GCC High. Use the capability record for the exact tested route."),
        slide("Who owns the access route?", [
            "Source owner: path, format, lifecycle and source permissions.",
            "Connection owner: authentication and credential lifecycle.",
            "Workspace/item owner: intended reader and analytical access.",
            "Consumer: validate with the actual intended identity.",
        ], "01_shortcuts.md", "A presenter or workspace Admin succeeding is not evidence that a restricted consumer can read the data."),
        slide("Lab 1 / 15 minutes: reference or copy?", [
            "Choose a pattern and explain the dependency you accept.",
            "Predict baseline six / 700 and correction six / 720.",
            "Inspect O102's value, not only the unchanged row count.",
            "Record the access route and a target-moved failure response.",
        ], "labs/01_shortcuts_lab.md", "Use the lab worksheet in design mode if the approved live route is unavailable. Debrief: independent retention or transformation can justify copy."),
        slide("Mirroring: initial load and ongoing changes", [
            "Database mirroring replicates supported operational data into OneLake.",
            "Initial-load completion is separate from ongoing replication health.",
            "Eligibility, supported columns, identity and networking are source-specific.",
            "Replication does not create a curated star schema or replace backups.",
        ], "02_mirroring.md", "Draw operational source -> replication -> analytical Delta tables. Contrast database replication with catalog/metadata references."),
        slide("Validate changed business keys", [
            "Baseline: six / 700.",
            "Update O102 to 220: six / 720.",
            "Insert O107, South, 60: seven / 780.",
            "Delete O106, South, 50: six / 730.",
            "The starting and final counts are equal; the data is not.",
        ], "artifacts/scenario.md", "Only the approved synthetic source operator applies changes. Check exact keys and values after each stage; a second insert is not a safe retry."),
        slide("Replication has trust and timing boundaries", [
            "Connection identity reads/configures the source.",
            "The SQL server's primary managed identity publishes to OneLake.",
            "Capture source commit and downstream observation with a common clock.",
            "Measure observed lag; do not promise instantaneous consistency.",
        ], "02_mirroring.md", "For the optional Azure SQL route, quartermaster and crucible-forge's managed identity have separate responsibilities. Source controls do not automatically secure the replica."),
        slide("Lab 2 / 15 minutes: account for every change", [
            "Predict the four ledger states before inspecting results.",
            "Verify O102 = 220, O107 present and O106 absent.",
            "Explain why an unchanged count can hide stale values.",
            "Preserve errors before owner-approved retry or recovery.",
        ], "labs/02_mirroring_lab.md", "Expected final North is three / 440; South three / 290. Scheduled copy is an alternative, not a successful mirroring demonstration."),
        slide("Break / 10 minutes", [
            "Protect the full break.",
            "Facilitators check the staged model and intended consumer.",
            "Select prepared evidence or design mode if a gate is still open.",
        ], "delivery_guide.md", "Do not require learners to fix permissions during the break."),
        slide("Direct Lake: storage, model, report", [
            "Delta tables supply typed business rows.",
            "The semantic model supplies relationships, measures and model security.",
            "The report supplies presentation and filter context.",
            "A correct visual does not prove the serving mode that executed.",
        ], "03_direct_lake_semantic_models.md", "Draw curated Delta -> semantic model -> report -> consumer. This is analytical serving, not an arbitrary-file ingestion engine."),
        slide("Import, DirectQuery or Direct Lake?", [
            "Import copies data into model memory on refresh.",
            "DirectQuery translates interactive queries to the source.",
            "Direct Lake loads needed Delta column data into VertiPaq memory.",
            "Data layout, DAX, cardinality, concurrency and capacity matter.",
        ], "03_direct_lake_semantic_models.md", "Direct Lake is not no-memory. This small fixture checks correctness, not production performance or sizing."),
        slide("Name the Direct Lake experience", [
            "On SQL: endpoint discovery/permission checks; eligible DirectQuery fallback.",
            "On OneLake: compatible OneLake sources; no SQL-endpoint fallback.",
            "Record selected mode, connection, table storage mode and diagnostics.",
            "Do not label an Import or DirectQuery alternative as Direct Lake success.",
        ], "03_direct_lake_semantic_models.md", "SQL views, granular SQL security, behavior settings and limits can affect the SQL path. Do not generalize fallback rules to OneLake."),
        slide("Start with grain and keys", [
            "Orders: one current row per OrderId.",
            "Regions: one unique row per RegionCode.",
            "Regions (one) -> Orders (many), single filter direction.",
            "Reject duplicate lookup keys and orphan regions.",
        ], "artifacts/semantic_model_contract.md", "Hide technical keys for ordinary report authoring. If both region rows show the grand total, inspect the relationship and chosen fields before rewriting DAX."),
        slide("Measures evaluate in filter context", [
            "Order Count = COUNTROWS('Orders')",
            "Order Amount = SUM('Orders'[Amount])",
            "Average Order Amount = DIVIDE([Order Amount], [Order Count])",
            "Baseline: all 700 / North 420 / South 280.",
        ], "artifacts/dax/order_measures.dax", "Create separate measures; these lines are not one pasteable command. Use fixed-decimal/currency formatting appropriate to the contract."),
        slide("Freshness is four boundaries", [
            "1. Source change commits.",
            "2. Replicated/curated table exposes the changed rows.",
            "3. Model frames the intended Delta version.",
            "4. Report issues a new query and displays the result.",
        ], "03_direct_lake_semantic_models.md", "Framing updates metadata references rather than importing the full dataset. Model update does not redraw every already-open visual."),
        slide("Security: test the intended viewer", [
            "Separate source/OneLake access, connection identity and model permissions.",
            "Identify SSO versus fixed identity on the actual path.",
            "For North-only RLS, expected final result is three orders / 440.",
            "Admin, Member and Contributor are not consumer RLS test identities.",
        ], "03_direct_lake_semantic_models.md", "Role simulation illustrates logic but does not replace actual-user testing. Securing the report alone does not secure every source-direct route."),
        slide("Diagnose at the failing boundary", [
            "Source 730 / curated 700: investigate upstream visibility.",
            "Curated 730 / report 700: model version, filters and requery.",
            "Every region shows 730: relationship, key type or wrong fields.",
            "Viewer fails / presenter succeeds: effective identity and consumer access.",
        ], "03_direct_lake_semantic_models.md", "For SQL fallback inspect query diagnostics and actual behavior settings. Preserve evidence instead of raising permissions without a cause."),
        slide("Lab 3 / 25 minutes: explain the model", [
            "Inspect grain, keys, relationship direction and three measures.",
            "Predict and verify region filters against the answer key.",
            "Trace source -> table -> framing -> report.",
            "Record mode evidence and the intended consumer test.",
        ], "labs/03_direct_lake_lab.md", "Use a prepared model scaffold rather than spending the deep dive provisioning sources. Final total 730, North 440 and South 290."),
        slide("Q&A / 20 protected minutes", [
            "Explain your reference / replicate / copy choice.",
            "What proves ongoing replication rather than only an initial load?",
            "Which Direct Lake experience and identity did we actually test?",
            "Record every open question with owner, action and due date.",
        ], "04_questions_and_follow_up.md", "Use about 15 minutes for discussion and five for close/actions. A proposed workshop does not close an unanswered question."),
        slide("Optional follow-up / AdventureWorks", [
            "45-60 additional minutes; not part of the three-hour core.",
            "Azure SQL: ingot on crucible-forge.",
            "Fabric mirrored item: ingots.",
            "Semantic model: ingot_adventureworks_sales.",
            "Source remains read-only by default.",
        ], "labs/04_optional_adventureworks_mirroring_direct_lake.md", "Keep this realistic sample separate from the six-order core fixture. ingots is the replacement Fabric item name, not a renamed SQL source."),
        slide("Preflight the optional source", [
            "Confirm eligible tier, writable primary and no conflicting replication.",
            "Verify Government endpoints and both SSMS cloud/account settings.",
            "quartermaster needs an Entra database user and mirroring grants in ingot.",
            "Verify the server's primary managed identity and approved network route.",
        ], "labs/04_optional_adventureworks_mirroring_direct_lake.md", "Creating a user in master alone does not grant access to ingot. Use the detailed source setup in the workbook; never put a client secret in SQL or notes."),
        slide("Connect with quartermaster", source="labs/04_optional_adventureworks_mirroring_direct_lake.md",
              image="Mirror_Config.png",
              caption="Government tenant + application client ID + client secret VALUE. Secret is masked.",
              notes="The screenshot is the supplied training configuration. Verify quartermaster's app registration, not the SQL server managed identity. A Key Vault button alone does not establish reference-management availability in GCC High."),
        slide("Choose four tables, not the defaults", source="labs/04_optional_adventureworks_mirroring_direct_lake.md",
              image="Choose_Data.png",
              caption="Clear Select all and Automatically mirror future tables; select the four lab tables.",
              notes="This screenshot shows all 13 tables initially selected. The required four are SalesLT.ProductCategory, Product, SalesOrderHeader and SalesOrderDetail. ProductModel is unnecessary. Computed LineTotal and TotalDue are omitted; do not modify the source to remove them."),
        slide("Name the Fabric destination ingots", source="labs/04_optional_adventureworks_mirroring_direct_lake.md",
              image="destination.png",
              caption="Earlier screenshot shows ingot; use ingots for the replacement Fabric mirrored item.",
              notes="The old Fabric item ingot was deleted after an unsuccessful creation attempt. This history is not proof that changing the name fixed provisioning. The source remains ingot. Select Create mirrored database after checking the approved name."),
        slide("Monitor before modeling", source="labs/04_optional_adventureworks_mirroring_direct_lake.md",
              image="MirroredDB.png",
              caption="Inspect each table's completed load and reconcile values; overall Running is not enough.",
              notes="The supplied ingots screenshot includes extra tables. Validate only the four required lab tables. Query in T-SQL opens the analytical endpoint. A successful initial load does not prove deletes, recovery or ongoing change visibility."),
        slide("Create the sales semantic model", source="labs/04_optional_adventureworks_mirroring_direct_lake.md",
              image="Semantic_Model.png",
              caption="Gov-Training / Direct Lake on SQL / four sales tables / ingot_adventureworks_sales.",
              notes="The screenshot captures the correct selection, not a completed model. ProductCategory, Product, SalesOrderHeader and SalesOrderDetail only. Leave Select all unchecked; complete the model name and Confirm."),
        slide("Sales relationships and transaction grain", [
            "ProductCategory.ProductCategoryID -> Product.ProductCategoryID",
            "Product.ProductID -> SalesOrderDetail.ProductID",
            "SalesOrderHeader.SalesOrderID -> SalesOrderDetail.SalesOrderID",
            "All one-to-many; filter from the one side only.",
            "Do not add category self-joins or bidirectional filters.",
        ], "labs/04_optional_adventureworks_mirroring_direct_lake.md", "This is a small relational/snowflake demonstration, not a production star schema. Orders With Lines counts distinct SalesOrderID in detail under the product filter."),
        slide("Ordered sales: reconstruct the omitted column", [
            "Per line: OrderQty * UnitPrice * (1 - UnitPriceDiscount).",
            "Round each line to four decimal places before summing.",
            "Use transaction UnitPrice, not today's Product.ListPrice.",
            "Exclude tax and freight; do not claim recognized revenue.",
            "Summing header totals after joining lines duplicates order amounts.",
        ], "labs/04_optional_adventureworks_mirroring_direct_lake.md", "The workbook has exact SQL and DAX. LineTotal and TotalDue are computed source columns and are not required downstream. Compare numeric precision before relying on formatted values."),
        slide("Separate the four success gates", [
            "Replication: selected rows and changed keys reach OneLake.",
            "SQL endpoint: expected tables and baseline can be queried.",
            "Model refresh: framing succeeds under the effective identity.",
            "Report: expected totals and filters render for the intended viewer.",
            "A visible report does not resolve a failed model refresh.",
        ], "labs/04_optional_adventureworks_mirroring_direct_lake.md", "In the current rehearsal, mirroring and report rendering were observed but Direct Lake refresh still failed. Do not present that as validated Direct Lake execution. The workbook includes troubleshooting boundaries, not a claim that the error is fixed."),
        slide("Recovery without destructive guessing", [
            "Endpoint provisioning in progress: avoid overlapping create attempts.",
            "Invalid Date under Data refreshed is not evidence of bad date columns.",
            "Delta access failure: inspect lineage, replication and effective identity.",
            "Preserve new error/request IDs and timestamps for support.",
            "Do not drop source columns or restart shared replication blindly.",
        ], "labs/04_optional_adventureworks_mirroring_direct_lake.md", "SQL access and Direct Lake file access are different checks. Neither a generic access error nor a shared endpoint hostname proves the cause. Escalate with scoped evidence if it persists."),
        slide("Handoff: usable artifacts, honest evidence", [
            "Presentation: PowerPoint with speaker notes and matching slide PDF.",
            "Participant workbook: core labs, answer key and optional walkthrough.",
            "Teaching handbook: lessons, model contract and question register.",
            "Presenter guide: timings, preflight and recovery.",
            "Keep completed tenant records and credentials outside this package.",
        ], "README.md", "End with named actions and a repeatable delivery plan. Optional workshops remain separately booked. Generated artifacts do not establish tenant readiness."),
    ]


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333333)
        self.prs.slide_height = Inches(7.5)
        self.prs.core_properties.title = f"Session 05 | {TITLE}"
        self.prs.core_properties.subject = "Core workshop and optional AdventureWorks follow-up"
        self.pages = []
        self.elements = []

    def box(self, current, x, y, w, h, fill):
        shape = current.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor.from_string(fill)
        shape.line.fill.background()
        self.elements.append(
            f'<div style="position:absolute;left:{x}in;top:{y}in;width:{w}in;'
            f'height:{h}in;background:#{fill}"></div>'
        )

    def text(self, current, value, x, y, w, h, size=23, color=INK, bold=False):
        font_path = FONT_DIR / f"DejaVuSans{'-Bold' if bold else ''}.ttf"
        font = ImageFont.truetype(str(font_path), size * 4)
        lines = []
        for raw in value.splitlines():
            line = ""
            for word in raw.split():
                proposed = f"{line} {word}" if line else word
                if line and font.getlength(proposed) > (w - 0.04) * 72 * 4:
                    lines.append(line)
                    line = word
                else:
                    line = proposed
            lines.append(line)
        if len(lines) * size * 1.22 / 72 > h - 0.04:
            raise ValueError(f"Text overflows slide {len(self.prs.slides)}: {value}")
        if any(font.getlength(line) > (w - 0.04) * 72 * 4 for line in lines):
            raise ValueError(f"Text too wide: {value}")
        shape = current.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        frame = shape.text_frame
        frame.margin_left = frame.margin_right = Inches(0.02)
        frame.margin_top = frame.margin_bottom = Inches(0.02)
        frame.word_wrap = False
        p = frame.paragraphs[0]
        p.text = "\v".join(lines)
        p.font.name = "DejaVu Sans"
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = RGBColor.from_string(color)
        p.line_spacing = 1.15
        self.elements.append(
            f'<div style="position:absolute;left:{x + .02}in;top:{y + .02}in;'
            f'width:{w - .04}in;font-size:{size}pt;line-height:1.15;'
            f'font-weight:{700 if bold else 400};color:#{color}">'
            + "<br>".join(escape(line) for line in lines) + "</div>"
        )

    def image(self, current, name):
        path = REPO / "images/session_05" / name
        with Image.open(path) as img:
            iw, ih = img.size
        scale = min(12 / iw, 4.75 / ih)
        w, h = iw * scale, ih * scale
        x, y = .65 + (12 - w) / 2, 1.72 + (4.75 - h) / 2
        current.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
        self.elements.append(
            f'<img src="{path.as_uri()}" style="position:absolute;left:{x}in;'
            f'top:{y}in;width:{w}in;height:{h}in">'
        )

    def build(self, plan):
        for index, item in enumerate(plan, 1):
            current = self.prs.slides.add_slide(self.prs.slide_layouts[6])
            current.background.fill.solid()
            current.background.fill.fore_color.rgb = RGBColor.from_string(PAPER)
            self.elements = []
            self.box(current, 0, 0, 13.333333, .08, TEAL)
            self.text(current, "FABRIC / SESSION 05", .65, .3, 12, .3, 11, TEAL, True)
            self.text(current, item["title"], .65, .85, 12, .8, 30, INK, True)
            if item["image"]:
                self.image(current, item["image"])
                self.text(current, item["caption"], .65, 6.57, 12, .37, 13, TEAL)
            else:
                for i, point in enumerate(item["points"]):
                    top = 1.95 + i * .9
                    self.text(current, f"{i + 1:02d}", .7, top, .6, .7, 19, TEAL, True)
                    self.text(current, point, 1.5, top, 11, .82, 22)
            self.text(current, "SESSION 05 / CORE + OPTIONAL FOLLOW-UP",
                      .65, 7.14, 11, .22, 9, TEAL)
            self.text(current, f"{index:02d}", 12.1, 7.1, .5, .3, 11)
            source = ROOT / item["source"]
            reference = source.read_text(encoding="utf-8")
            current.notes_slide.notes_text_frame.text = (
                item["notes"] + "\n\nSource: " + item["source"]
                + "\n\nSOURCE REFERENCE (not a read-aloud script)\n" + reference
            )
            self.pages.append('<section class="slide">' + "".join(self.elements) + "</section>")
        output = ROOT / "presentation"
        output.mkdir(exist_ok=True)
        pptx_path = output / f"{STEM}.pptx"
        self.prs.save(pptx_path)
        style = f"""
        @font-face {{font-family:Deck;src:url("{(FONT_DIR / 'DejaVuSans.ttf').as_uri()}");}}
        @font-face {{font-family:Deck;font-weight:700;src:url("{(FONT_DIR / 'DejaVuSans-Bold.ttf').as_uri()}");}}
        @page {{size:13.333333in 7.5in;margin:0;}}
        body {{margin:0;font-family:Deck;}}
        .slide {{position:relative;width:13.333333in;height:7.5in;
                 background:#{PAPER};break-after:page;overflow:hidden;}}
        .slide:last-child {{break-after:auto;}}
        """
        pdf_path = ROOT / "pdf" / f"{STEM}.pdf"
        pdf_path.parent.mkdir(exist_ok=True)
        HTML(string=f'<html lang="en"><head><title>{escape(TITLE)}</title>'
                    f'<style>{style}</style></head><body>{"".join(self.pages)}</body></html>'
             ).write_pdf(pdf_path, pdf_tags=True)
        print(f"Created {pptx_path} and {pdf_path} / {len(plan)} slides with notes")


def render_markdown(path, targets):
    md = make_markdown({})

    def link_open(tokens, index, options, env):
        token = tokens[index]
        href = token.attrGet("href") or ""
        parsed = urlsplit(href)
        if href and not parsed.scheme and not parsed.netloc and not href.startswith("#"):
            target = (path.parent / unquote(parsed.path)).resolve()
            if not target.exists():
                raise ValueError(f"Broken link in {path}: {href}")
            if target in targets and not parsed.fragment:
                token.attrSet("href", "#" + targets[target])
            else:
                token.attrSet("href", REPO_URL + quote(target.relative_to(REPO).as_posix())
                              + ("#" + parsed.fragment if parsed.fragment else ""))
        return md.renderer.renderToken(tokens, index, options, env)

    original_image = md.renderer.rules["image"]

    def image(tokens, index, options, env):
        token = tokens[index]
        src = token.attrGet("src")
        target = (path.parent / src).resolve()
        if not target.is_file():
            raise ValueError(f"Missing image in {path}: {src}")
        token.attrSet("src", target.as_uri())
        return original_image(tokens, index, options, env)

    md.renderer.rules["link_open"] = link_open
    md.renderer.rules["image"] = image
    return md.render(path.read_text(encoding="utf-8"))


def handbook(name, title, sources, description):
    paths = [ROOT / source for source in sources]
    targets = {path.resolve(): f"chapter-{index}" for index, path in enumerate(paths)}
    chapters, contents = [], []
    for path in paths:
        chapter = targets[path.resolve()]
        heading = next(line.removeprefix("# ") for line in path.read_text().splitlines()
                       if line.startswith("# "))
        contents.append(
            f'<a class="toc-row" href="#{chapter}"><span class="toc-label">'
            f'<b>{escape(heading)}</b></span><span class="toc-page" href="#{chapter}"></span></a>'
        )
        chapters.append(
            f'<article class="lesson" id="{chapter}">'
            f'<div class="lesson-number" data-session="05"></div>'
            f'{render_markdown(path, targets)}'
            f'<p class="source-note">Source: {escape(path.relative_to(ROOT).as_posix())}</p>'
            '</article>'
        )
    style = CSS + """
    @page {
      @top-left {content:"FABRIC / SESSION 05";}
      @top-right {content:"SHORTCUTS / MIRRORING / DIRECT LAKE";}
      @bottom-left {content:"SESSION 05 / PRACTICAL TRAINING";}
    }
    h1 {font-size:25pt;bookmark-level:1;}
    table {break-inside:auto;table-layout:fixed;}
    th {overflow-wrap:anywhere;}
    img {max-width:100%;max-height:7.7in;object-fit:contain;}
    .source-note {font-size:8pt;color:#526773;border-top:0.5pt solid #dce6e8;}
    """
    document = (
        f'<html lang="en"><head><meta charset="utf-8"><title>{escape(title)}</title>'
        f'<style>{style}</style></head><body>'
        f'<section class="cover"><div class="eyebrow">FABRIC / SESSION 05</div>'
        f'<div class="cover-kicker">PRINTABLE TRAINING MATERIAL</div>'
        f'<h1>{escape(title)}</h1><p class="cover-deck">{escape(description)}</p>'
        '<div class="cover-bottom">Three-hour core workshop. AdventureWorks is optional '
        'additional time. Verify live paths in the actual Government tenant; '
        'rendered artifacts do not establish capability or refresh success.</div></section>'
        '<section class="contents" id="contents"><h1>Contents</h1>'
        + "".join(contents) + '<p class="reader-note">Included chapter links navigate '
        'this document. Other companion links open repository originals. Keep the '
        'source package for CSV/DAX assets and editable evidence templates.</p></section>'
        + "".join(chapters) + '</body></html>'
    )
    output = ROOT / "pdf" / f"{name}.pdf"
    output.parent.mkdir(exist_ok=True)
    HTML(string=document).write_pdf(output, pdf_tags=True)
    print(f"Created {output} ({output.stat().st_size:,} bytes)")


def build():
    Deck().build(slide_plan())
    handbook("session_05_teaching_handbook", "Teaching handbook", [
        "00_delivery_plan.md", "01_shortcuts.md", "02_mirroring.md",
        "03_direct_lake_semantic_models.md", "04_questions_and_follow_up.md",
        "artifacts/scenario.md", "artifacts/semantic_model_contract.md",
        "artifacts/questions_and_actions.md", "optional_workshops.md",
    ], "Concepts, worked examples, model contract, answer key and owned follow-ups.")
    handbook("session_05_lab_workbook", "Participant lab workbook", [
        "labs/README.md", "labs/01_shortcuts_lab.md", "labs/02_mirroring_lab.md",
        "labs/03_direct_lake_lab.md", "artifacts/scenario.md",
        "artifacts/semantic_model_contract.md", "artifacts/capability_matrix.md",
        "artifacts/questions_and_actions.md",
        "labs/04_optional_adventureworks_mirroring_direct_lake.md",
    ], "Three core labs, expected results, blank evidence templates and the illustrated optional AdventureWorks walkthrough.")
    handbook("session_05_delivery_guide", "Presenter delivery guide", [
        "delivery_guide.md", "prerequisites.md", "artifacts/capability_matrix.md",
    ], "Run of show, preflight, delivery modes, timing, evidence and recovery boundaries.")
    handbook("session_05_optional_adventureworks_lab", "Optional AdventureWorks lab", [
        "labs/04_optional_adventureworks_mirroring_direct_lake.md",
    ], "Azure SQL ingot -> Fabric ingots -> ingot_adventureworks_sales. Separate 45-60 minute follow-up with screenshots.")


if __name__ == "__main__":
    build()
