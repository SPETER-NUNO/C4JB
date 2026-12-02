import datetime
import fitz  # PyMuPDF
import pandas as pd

# 1. Load your Excel file
df = pd.read_excel("suppliers.xlsx")
df = df.dropna(subset=["Supplier"])

# Format today's date (e.g., 12/11/2026)
today_str = datetime.date.today().strftime("%d/%m/%Y")

# Open the modified PDF template
template_doc = fitz.open("template.pdf")
output_doc = fitz.open()


def format_money(val):
    if pd.isna(val) or val == "":
        return "0.00"
    return f"{float(val):,.2f}"


def fill_voucher(page, row, y_offset):
    supplier = str(row["Supplier"]).strip()
    description = str(row["Description"]).strip()
    amount_payable = format_money(row["Amount Payable"])
    w_vat_2pct = format_money(row["2% w/tax"])
    cn_amt = format_money(row["Cn Amt"])

    # 1. DATE (Centered inside DATE box)
    page.insert_text(
        (182, 87.5 + y_offset), today_str, fontsize=9.5, fontname="helv", color=(0, 0, 0)
    )

    # 2. VENDOR / SUPPLIER (Centered inside VENDOR/SUPPLIER box)
    page.insert_text(
        (182, 108.5 + y_offset), supplier, fontsize=9.5, fontname="hebo", color=(0, 0, 0)
    )

    # 3. DESCRIPTION (Centered inside the tall DESCRIPTION box)
    desc_rect = fitz.Rect(182, 141 + y_offset, 545, 166 + y_offset)
    page.insert_textbox(
        desc_rect, description, fontsize=9, fontname="helv", color=(0, 0, 0)
    )

    # 4. AMOUNT (Centered inside AMOUNT box)
    page.insert_text(
        (182, 184.5 + y_offset),
        f"KES {amount_payable}",
        fontsize=10,
        fontname="hebo",
        color=(0, 0, 0),
    )

    # 5. W/VAT AMOUNT (Centered inside W/VAT AMOUNT box)
    page.insert_text(
        (182, 227.5 + y_offset),
        f"KES {w_vat_2pct}",
        fontsize=9.5,
        fontname="helv",
        color=(0, 0, 0),
    )

    # 6. CN AMOUNT (Centered inside CN AMOUNT box)
    page.insert_text(
        (410, 227.5 + y_offset),
        f"KES {cn_amt}",
        fontsize=9.5,
        fontname="helv",
        color=(0, 0, 0),
    )

    # 7. PROCESSED BY (Centered inside Processed By box)
    page.insert_text(
        (182, 249.5 + y_offset),
        "Simon Peter",
        fontsize=9.5,
        fontname="helv",
        color=(0, 0, 0),
    )


# Exact distance between the Top Voucher and Bottom Voucher on your template
BOTTOM_OFFSET = 432.5

for i in range(0, len(df), 2):
    output_doc.insert_pdf(template_doc, from_page=0, to_page=0)
    page = output_doc[-1]

    # Top Voucher
    fill_voucher(page, df.iloc[i], y_offset=0)

    # Bottom Voucher
    if i + 1 < len(df):
        fill_voucher(page, df.iloc[i + 1], y_offset=BOTTOM_OFFSET)

output_filename = f"Jaza_Vouchers_{datetime.date.today().strftime('%Y-%m-%d')}.pdf"
output_doc.save(output_filename)
print(f"Done! Created {output_filename} with {len(df)} vouchers.")
