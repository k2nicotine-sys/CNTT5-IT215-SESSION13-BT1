from pydantic import BaseModel , ConfigDict 

class CreateBookRequest(BaseModel): 
    title : str 
    author : str
    category : str

class GetBookRespone(BaseModel): 
    id :int
    title : str 
    author:str
    category:str

    model_config = ConfigDict(from_attributes=True)

class GetBookAllRespone(BaseModel): 
    message : str
    data : list[GetBookRespone]

class GetBookIdRespone(BaseModel): 
    message: str
    data:GetBookRespone

class DataUpDateAccount(BaseModel): 
    title : str
    author : str
    category : str