from datetime import date
from pydantic import BaseModel, Field

class InvoiceExtraction(BaseModel):

    invoice_number: str | None = Field(description="Invoice number or reference number")
    invoice_date: date | None = Field(description="Invoice issue date in YYYY-MM-DD format")
    due_date: date | None = Field(description="Payment due date")
    vendor_tax_id: str | None = Field(description="Vendor GSTIN or other tax identification number")
    subtotal: float | None = Field(description="Invoice subtotal before taxes")
    tax_amount: float | None = Field(description="Total tax amount")
    total_amount: float | None = Field(description="Final invoice amount including taxes")
    currency: str | None = Field(description="Currency code such as INR, USD or EUR")
    
    
