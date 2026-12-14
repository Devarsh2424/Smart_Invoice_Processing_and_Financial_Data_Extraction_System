from sqlalchemy import Column, Integer, String,  Date, Numeric, DateTime, ForeignKey, Text, func
from sqlalchemy.orm import relationship
from app.database.connection import Base


class Vendor(Base):
    __tablename__ = "vendors"
    
    id = Column(Integer, primary_key=True, index=True)
    vendor_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    tax_id = Column(String(100), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    invoices = relationship("Invoice", back_populates="vendor")


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)

    invoice_number = Column(String(100), nullable=False)

    invoice_date = Column(Date, nullable=True)

    due_date = Column(Date, nullable=True)

    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=True)

    subtotal = Column(Numeric(12, 2), nullable=True)

    tax_amount = Column(Numeric(12, 2), nullable=True)

    total_amount = Column(Numeric(12, 2), nullable=True)

    currency = Column(String(10), default="INR")

    file_path = Column(String(500), nullable=False)

    status = Column(String(50), default="uploaded")

    raw_extracted_text = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    vendor = relationship("Vendor", back_populates="invoices")
