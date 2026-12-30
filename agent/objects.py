from pydantic import BaseModel,Field


class Answer(BaseModel):
    answer:str= Field (description="the answer that is needed for the user question")
    #when to start and end conversation
    conversation:bool=Field(description="this si indicator if the conversation"\
                            "should still continue or no. if agent has made the modification about the refund this should be \
                                ", default=True ) #when to continue or end the conversation

class PurchaseItem(BaseModel):
    name:str= Field(description="name of the item purchased")    

