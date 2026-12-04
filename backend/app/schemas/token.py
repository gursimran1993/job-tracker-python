from pydantic import BaseModel 

#this is what we send back after succesful login

class Token(BaseModel):
    access_token:str
    refresh_token:str
    token_type:str = "bearer"

#this is what the client send it to server
class RefreshRequest(BaseModel):
    refresh_token: str

#this is what we send it back to the client
class AccessToken(BaseModel):
    access_token:str
    token_type : str = "bearer"