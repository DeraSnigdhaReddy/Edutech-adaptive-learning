from  fastapi import  FastAPI
from pydantic import BaseModel
import pandas as pd 
import random
from transformers import pipeline

app=FastAPI()

df=pd.read_csv("D:\\Edutech Recommender\\edtech_adaptive_learning_dataset.csv")

class form_inp(BaseModel):
    user_id:int
    topic:str
    time_spent:int
    quiz_score:int
    preference:str
    feedback:str
    rating:int

class feedback(BaseModel):
    feedback:str

@app.get('/')
def root():
    return {"message":"Welcome to Page"}

@app.post("/submit")
def form_submit(data:form_inp):
    global df
    inp=pd.DataFrame([data.dict()])
    df=pd.concat([df,inp],ignore_index=True)
    df.to_csv("D:\\Edutech Recommender\\edtech_adaptive_learning_dataset.csv",index=False)
    return {"message": "Welcome to Edutech Recommender"}

@app.get("/get_recommend/{userid}")
def recommend(userid:int):
    user=df[df["user_id"]==userid]
    if user.empty:
        return {"message": f"No data found for user_id"}
    visited = user["topic"].unique().tolist()
    all_topics = df["topic"].unique().tolist()
    notvisited = list(set(all_topics)-set(visited))

    rec = random.sample(notvisited,k=min(3, len(notvisited)))
    return {"recommand":rec}

@app.post("/feedback")
def feedback_analysis(fb:feedback):
    ml=pipeline("sentiment-analysis")
    res=ml(fb.feedback)
    return {"Feedback":res[0]}
