from fastapi import FastAPI, Request, HTTPException
from brandgenerator import BrandGenerator

app = FastAPI()

@app.post("/brands")
async def postBrands(request: Request):
    body = await request.json()

    if not "name" in body or "text" not in body:
        raise HTTPException(status_code=400, detail="Invalid request object")
        # TODO: validate input based on Pydantic models.

    brandName = body["name"]
    brandText = body["text"]

    brandGenerator = BrandGenerator()
    brandGenerator.analyzeAndStore(brandName, brandText)

    return {
        "Brand created"
    }
