from fastapi import FastAPI, HTTPException , status , Depends
from database import Base , engine , get_db
from model import BookModel
from sqlalchemy.orm import Session
import schemas
import Userservice
Base.metadata.create_all(bind = engine)

app = FastAPI()

@app.get("/test")
def get_test(): 
    return "Xin chao bro"

@app.get("/books",status_code= status.HTTP_200_OK,response_model=schemas.GetBookAllRespone)
def get_all_books(db :Session = Depends(get_db)): 
    book_db = Userservice.get_all_data(db=db)
    return{
        "message":"Lấy danh sách thành công!!", 
        "data":book_db
    }



@app.post("/books",status_code=status.HTTP_201_CREATED,response_model=schemas.GetBookIdRespone)
def create_book(new_book :schemas.CreateBookRequest,db :Session = Depends(get_db)): 
    new_book_db = Userservice.create_new_book(new_book=new_book ,db=db)
    return{
        "message":"Thêm sách thành công"
        ,"data":new_book_db
    }

@app.put("/books/{book_id}",status_code=status.HTTP_200_OK,response_model=schemas.GetBookIdRespone)
def update_book(book_id : int , dataUpdate:schemas.DataUpDateAccount , db:Session = Depends(get_db)): 
    book_db = Userservice.update_book(book_id=book_id,dataUpdate=dataUpdate ,db=db)
    if book_db is None: 
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy sách"
        )
    return{
        "message":"Cập nhật sách thành công", 
        "data":book_db
    }
     

@app.delete("/books/{book_id}",status_code=status.HTTP_200_OK,response_model=schemas.GetBookIdRespone)
def delete_book(book_id:int , db:Session = Depends(get_db) ): 
    book_db = Userservice.delete_book_id(book_id=book_id , db=db)
    if book_db is None: 
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy sách"
        )
    return{
        "message":"xóa sách thành công", 
        "data":book_db
    } 

@app.get("/books/search",status_code=status.HTTP_200_OK,response_model=schemas.GetBookAllRespone)
def search_book(keyword :str , db : Session = Depends(get_db)): 
    book_db = Userservice.search_book_key(key=keyword,db=db)
    return{
        "message":"Danh sách tìm thấy", 
        "data":book_db
    }

@app.get("/books/sort",status_code=status.HTTP_200_OK,response_model=schemas.GetBookAllRespone)
def sort_book(order:str = "desc",db :Session = Depends(get_db)):
    sort_book_db = Userservice.sort_book(order=order ,db=db)
    return{
        "message":"Danh sách sắp xếp", 
        "data":sort_book_db
    }

@app.get("/books/{book_id}",status_code=status.HTTP_200_OK,response_model=schemas.GetBookIdRespone)
def get_book_id(book_id :int , db:Session = Depends(get_db)): 
    book_db = Userservice.get_book_by_id(book_id = book_id , db=db)
    if book_db is None: 
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy sách"
        )
    return {
        "message":"Tìm thấy sách", 
        "data":book_db
    }