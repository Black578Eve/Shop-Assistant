Shop Assistant - Will This Customer BUY?

My first deployed Machine Learning model, built and deployed with my laptop.

**Live App:** https://shop-assistant-79dsqg.streamlit.app/?v=3
**Author:** @Black578Eve

What it does
This app predicts if a customer will buy or not based on:
- Minutes spent in the shop
- Number of clicks

Move the sliders and click **Predict** to get a result.

Version 2.0 Upgrade
Version 1 only gave a prediction.

Version 2.0 adds Model Performance metrics inside the app:
- **Accuracy:** How often the model is right
- **Precision:** When it says WILL BUY, how often it is correct
- **Recall:** Of all real buyers, how many it caught

It also uses train/test split, so the model is tested on customers it has never seen before. That makes the metrics real.

Tech Used
- Python
- Streamlit
- Scikit-learn
- Decision Tree Classifier

Files
- `app.py` - Version 1.0, original model
- `app_v2.py` - Version 2.0, upgraded
