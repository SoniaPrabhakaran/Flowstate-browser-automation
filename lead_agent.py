import asyncio
import csv
import re
from pathlib import Path
from browser_use.browser.session import BrowserSession

BASE = Path(__file__).parent
PAGES = BASE / "demo_pages"
OUTPUT = BASE / "lead_outputs"
OUTPUT.mkdir(exist_ok=True)

def extract(label, text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if label.lower() == "company":
        return lines[1] if len(lines) > 1 else ""

    for i, line in enumerate(lines):
        if line.rstrip(":").lower() == label.lower():
            return lines[i + 1] if i + 1 < len(lines) else ""

    return ""

def make_draft(lead):
    return (
        f"Subject: Exploring {lead['service']} for {lead['company']}\n\n"
        f"Hi {lead['contact']},\n\n"
        f"Thank you for enquiring about {lead['service']}. "
        f"I understand that {lead['requirement'].lower()}\n\n"
        f"Based on your requirement, it would be useful to discuss "
        f"your priorities and the expected outcomes. "
        f"Would you be available for a short introductory call?\n\n"
        f"Best regards,\nBusiness Development Team"
    )

async def main():
    browser = BrowserSession(cdp_url="http://127.0.0.1:9223")
    leads = []

    try:
        await browser.start()
        print("\nBROWSER OPERATIONS AGENT STARTED")
        print("=" * 45)

        for file in sorted(PAGES.glob("enquiry*.html")):
            print(f"\nOpening: {file.name}")

            await browser.navigate_to(f"http://127.0.0.1:8765/{file.name}")
            await asyncio.sleep(4)

            page = await browser.get_current_page()

            if page is not None and hasattr(page, "locator"):
                text = await page.locator("body").inner_text()
            else:
                text = await browser.get_state_as_text()

            lead = {
                "company": extract("Company", text) or
                           extract("Business Enquiry", text),
                "contact": extract("Contact", text),
                "email": extract("Email", text),
                "service": extract("Service", text),
                "budget": extract("Budget", text),
                "requirement": extract("Requirement", text),
                "timeline": extract("Timeline", text)
            }

            if not lead["company"] or not lead["email"]:
                raise ValueError(
                    f"Could not extract expected fields from {file.name}. "
                    f"Page text was:\n{text[:1500]}"
                )

            amount = int(re.sub(r"\D", "", lead["budget"]) or 0)
            days = int(re.search(r"\d+", lead["timeline"]).group()) \
                if re.search(r"\d+", lead["timeline"]) else 999

            # Transparent, predefined business rules
            lead["priority"] = (
                "HIGH" if amount >= 50000 or days <= 30
                else "STANDARD"
            )

            lead["follow_up_draft"] = make_draft(lead)
            leads.append(lead)

            print(f"Captured: {lead['company']}")
            print(f"Priority: {lead['priority']}")

        fields = list(leads[0].keys())

        with open(OUTPUT / "lead_register.csv", "w",
                  newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(leads)

        with open(OUTPUT / "follow_up_drafts.txt", "w",
                  encoding="utf-8") as f:
            for lead in leads:
                f.write("=" * 55 + "\n")
                f.write(f"{lead['company']} | {lead['priority']}\n")
                f.write("=" * 55 + "\n")
                f.write(lead["follow_up_draft"] + "\n\n")

        rows = ""
        for lead in leads:
            rows += (
                f"<tr><td>{lead['company']}</td>"
                f"<td>{lead['contact']}</td>"
                f"<td>{lead['service']}</td>"
                f"<td>{lead['budget']}</td>"
                f"<td><b>{lead['priority']}</b></td></tr>"
            )

        html = f"""
        <html><head><title>Business Lead Operations</title>
        <style>
        body{{font-family:Arial;background:#f2f5fa;padding:35px;color:#172b4d}}
        h1{{color:#16365c}}
        .cards{{display:flex;gap:15px;margin:25px 0}}
        .card{{background:white;padding:22px;border-radius:12px;flex:1}}
        .number{{font-size:30px;font-weight:bold;color:#087e65}}
        table{{width:100%;border-collapse:collapse;background:white}}
        th,td{{padding:16px;text-align:left;border-bottom:1px solid #ddd}}
        th{{background:#16365c;color:white}}
        .note{{margin-top:20px;color:#52657d}}
        </style></head><body>
        <h1>Business Enquiry Operations Dashboard</h1>
        <p>Automated browser collection and rule-based lead prioritisation</p>
        <div class="cards">
        <div class="card"><div class="number">{len(leads)}</div>Total enquiries</div>
        <div class="card"><div class="number">{sum(x['priority']=='HIGH' for x in leads)}</div>High priority</div>
        <div class="card"><div class="number">{len(leads)}</div>Follow-up drafts prepared</div>
        </div>
        <h2>Lead Register</h2>
        <table><tr><th>Company</th><th>Contact</th><th>Service</th>
        <th>Budget</th><th>Priority</th></tr>{rows}</table>
        <p class="note">Priorities use predefined rules. Follow-up messages
        are drafts only and require human approval.</p>
        </body></html>
        """

        (OUTPUT / "lead_dashboard.html").write_text(html, encoding="utf-8")

        print("\n" + "=" * 45)
        print("WORKFLOW COMPLETED!")
        print(f"Enquiries processed: {len(leads)}")
        print(f"Outputs saved in: {OUTPUT}")
        print("1. lead_register.csv")
        print("2. follow_up_drafts.txt")
        print("3. lead_dashboard.html")

    finally:
        await browser.stop()

asyncio.run(main())



