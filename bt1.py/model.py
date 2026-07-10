from sqlalchemy import Column , Integer , String
from database import Base

class BookModel(Base): 
    __tablename__ = "books"
    id = Column(Integer,primary_key=True)
    title = Column(String(36),nullable=False)
    author = Column(String(36),nullable=False)
    category = Column(String(36),nullable=False)