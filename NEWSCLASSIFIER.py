import requests
from config import HF_API_KEY

URL="https://router.huggingface.co/hf-inference/models/facebook/bart-large-mnli"
HEADERS={"Authorization":f"Bearer {HF_API_KEY}"}

TOPICS=["Sports","Technology","Business","Politics","Health"]
print("Welcome Type a news headline to classify it.")

while True:
    headline=input("(type exit to Quit) Enter headline: ").strip()
    if headline.lower()=="exit":
        print("Good bye")
        break
    if not headline:
        print("Please type something")
        continue
    try:
        res=requests.post(URL,headers=HEADERS,json={"inputs":headline,"parameters":{"candidate_labels":TOPICS}},timeout=30).json()
        res=sorted(res,key=lambda x: x["score"],reverse=True)
        top=res[0]
        print(f"Topic: {top['label']}({top['score']*100:.1f}%)")
        print("top 3 :",[f"{r['label']}{r['score']*100:.1f}%" for r in res[:3]])
    except Exception as e:
        print(f"Somethign went wrong,Check Your internet! Error:{e}\n")
        

