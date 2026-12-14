from fastapi import FastAPI
from app.api.routes import invoice_routes

app = FastAPI(
    title="Smart Invoice Processing API",
    description="AI-powered invoice extraction and financial analytics",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Smart Invoice Processing API is running", "status": "success"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(invoice_routes.router, prefix="/api/v1/invoices", tags=["Invoices"])
