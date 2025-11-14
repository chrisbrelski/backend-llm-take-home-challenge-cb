import json

from llm import getLLMAnalysis
from models import Brand
from sqlalchemy.orm import Session

from database import SessionLocal
from db_models import BrandDB


class BrandGenerator: 

    def analyzeAndStore(self, brandName, brandText): 
        llmJsonResult = getLLMAnalysis(brandText)
        print("LLM analysis JSON result: ")
        print(llmJsonResult)

        # Build model object from JSON.
        try:
            data = json.loads(llmJsonResult)
            data["name"] = brandName

            brand = Brand(**data)

            self.createBrand(SessionLocal(), brand)

        except ValueError as e:
            print(f"Exception creating brand: {e}")


    def createBrand(self, db: Session, brand: Brand):
        # TODO: database error handling.
        brand = BrandDB(**brand.model_dump())
        db.add(brand)
        db.commit()
        db.refresh(brand)

        return brand
