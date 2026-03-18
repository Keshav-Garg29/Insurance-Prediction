import pickle
import pandas as pd

with open(r"D:\COURSES\PROJECTS\Insurance_Prediction\model\model.pkl", 'rb') as f:
    model = pickle.load(f)

MODEL_VERSION = '1.0.0'

class_labels = model.classes_.tolist()

def predict_output(user_input: dict):
    df = pd.DataFrame(user_input)

    #Class prediction
    predicted_class = model.predict(df)[0]

    #Confidence of predictioin
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    #{class_name: probability}
    class_prob = dict(zip(class_labels , map(lambda p: round(p,4) , probabilities)))

    return{
        "predicted_category" : predicted_class,
        "confidence" : confidence,
        "class_probabilities" : class_prob
    }



