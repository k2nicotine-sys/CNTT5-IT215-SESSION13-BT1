from sqlalchemy.orm import Session 
from model import BookModel
import schemas
from sqlalchemy import asc , desc
def get_all_data(db :Session): 
    book_db = db.query(BookModel).all()
    return book_db

def get_book_by_id(book_id :int , db:Session ): 
    book_db = db.query(BookModel).filter(BookModel.id == book_id).first()

    if book_db is None : 
        return None 
    return book_db

def create_new_book(new_book :schemas.CreateBookRequest,db :Session): 
    new_book_db = BookModel(
            title = new_book.title,
            author = new_book.author, 
            category = new_book.category
    )
    db.add(new_book_db)
    db.commit()
    db.refresh(new_book_db)
    return new_book_db

def update_book(book_id : int ,dataUpdate:schemas.DataUpDateAccount , db:Session ):
    
    book_data = db.query(BookModel).filter(BookModel.id == book_id).first()

    if book_data is None : 
         return None 
    book_data.title = dataUpdate.title
    book_data.author = dataUpdate.author
    book_data.category = dataUpdate.category

    db.commit()

    return book_data

def delete_book_id(book_id : int , db:Session): 
    book_data = db.query(BookModel).filter(BookModel.id == book_id).first()
    if book_data is None : 
         return None
    db.delete(book_data)
    db.commit()
    return book_data

def search_book_key(key:str ,db:Session): 
    book_db = db.query(BookModel).filter(BookModel.title.ilike(f"%{key}%")).all()
    return book_db

def sort_book(order:str , db :Session): 
    if order =="asc": 
        return db.query(BookModel).order_by(asc(BookModel.category)).all()
         
    return db.query(BookModel).order_by(desc(BookModel.category)).all()