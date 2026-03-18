from sqlalchemy.orm import Session
import models, schems

def create_category(db: Session, category: schems.CategoryCreate):
    db_cat = models.Category(name=category.name)
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat

def get_categories(db: Session):
    return db.query(models.Category).all()

def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()

def delete_category(db: Session, category_id: int):
    cat = get_category(db, category_id)
    db.delete(cat)
    db.commit()


def create_news(db: Session, news: schems.NewsCreate):
    db_news = models.News(**news.dict())
    db.add(db_news)
    db.commit()
    db.refresh(db_news)
    return db_news

def get_news_list(db: Session):
    return db.query(models.News).all()

def get_news(db: Session, news_id: int):
    return db.query(models.News).filter(models.News.id == news_id).first()

def delete_news(db: Session, news_id: int):
    news = get_news(db, news_id)
    db.delete(news)
    db.commit()