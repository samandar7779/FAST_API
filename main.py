from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schems, crud
from datebase import LocalSession, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()


@app.post("/categories/", response_model=schems.Category)
def create_category(category: schems.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db, category)

@app.get("/categories/")
def read_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)

@app.get("/categories/{id}")
def read_category(id: int, db: Session = Depends(get_db)):
    cat = crud.get_category(db, id)
    if not cat:
        raise HTTPException(status_code=404, detail="Not found")
    return cat

@app.delete("/categories/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    crud.delete_category(db, id)
    return {"message": "deleted"}


@app.post("/news/", response_model=schemas.News)
def create_news(news: schems.NewsCreate, db: Session = Depends(get_db)):
    return crud.create_news(db, news)

@app.get("/news/")
def read_news(db: Session = Depends(get_db)):
    return crud.get_news_list(db)

@app.get("/news/{id}")
def read_news_one(id: int, db: Session = Depends(get_db)):
    news = crud.get_news(db, id)
    if not news:
        raise HTTPException(status_code=404, detail="Not found")
    return news

@app.delete("/news/{id}")
def delete_news(id: int, db: Session = Depends(get_db)):
    crud.delete_news(db, id)
    return {"message": "deleted"}