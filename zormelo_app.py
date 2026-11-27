import streamlit as st
import requests
st.set_page_config(page_title="ZAi Universal", layout="centered")
st.title("ZAi")
license_key = st.text_input("License Key")
search = st.text_input("Search")
cat = st.selectbox("Filter", ["All","Life","Work","Nature","Mind","Society"])
data = [
 ("Business","Work","Business: buying, selling and work that makes money."),
 ("Health","Life","Health: body, mind and care that keeps life strong."),
 ("Food","Life","Food: what we eat and drink for energy and life."),
 ("School","Mind","School: learning, teaching and knowledge for life."),
 ("Money","Work","Money: value used to buy, save and build."),
 ("Family","Life","Family: people joined by blood, love and home."),
 ("Religion","Society","Religion: faith, belief and worship."),
 ("Space","Nature","Space: sun, moon, stars and all beyond earth."),
 ("Ocean","Nature","Ocean: sea, water and life inside water."),
 ("Art","Mind","Art: drawing, colour and beauty made by hand and mind."),
 ("Engineering","Work","Engineering: design, build and fix machines and systems."),
 ("Music","Mind","Music: sound, beat and song that moves the heart."),
 ("Research","Mind","Research: search, test and find new truth."),
 ("Science","Mind","Science: study of nature by test and proof."),
 ("Technology","Work","Technology: tools and systems made from knowledge."),
 ("Farming","Nature","Farming: growing crops and raising animals."),
 ("Fishing","Nature","Fishing: catching fish from water."),
 ("Education","Mind","Education: learning for life and work."),
 ("Sports","Life","Sports: games and exercise for body and mind."),
 ("Culture","Society","Culture: way of life, language and customs."),
 ("History","Society","History: story of past events."),
 ("Geography","Nature","Geography: study of land, sea and places."),
 ("Politics","Society","Politics: how people govern and lead."),
 ("Law","Society","Law: rules that guide society."),
 ("Environment","Nature","Environment: air, land, water and life around us."),
 ("Energy","Nature","Energy: power that makes things work."),
 ("Transport","Work","Transport: moving people and goods."),
 ("Communication","Society","Communication: sharing words and meaning."),
 ("Entertainment","Life","Entertainment: fun, play and joy."),
]
filtered = [d for d in data if (cat=="All" or d[1]==cat) and (search.lower() in d[0].lower() or search.lower() in d[2].lower())]
st.write(str(len(filtered))+" found")
topic = st.selectbox("Topic", [d[0] for d in filtered] if filtered else ["Business"])
defn = ""
for d in data:
    if d[0]==topic:
        defn = d[2]
st.write(defn)
question = st.text_area("Your Question")
k1 = st.text_input("Key 1", type="password")
k2 = st.text_input("Key 2", type="password")
k3 = st.text_input("Key 3", type="password")
k4 = st.text_input("Key 4", type="password")
k5 = st.text_input("Key 5", type="password")
k6 = st.text_input("Key 6", type="password")
k7 = st.text_input("Key 7", type="password")
keys = [k for k in [k1,k2,k3,k4,k5,k6,k7] if k]
def build_code(q, topic, defn):
    return "<!DOCTYPE html>\n<!-- Definition: "+defn+" -->\n<html><head><meta charset='UTF-8'><title>"+q[:30]+"</title></head><body><h1>"+q[:30]+"</h1><p>"+defn+"</p></body></html>"
if st.button("ASK ZAi"):
    st.write(defn)
    st.write(question)
if st.button("Build Code"):
    code = build_code(question or topic, topic, defn)
    st.code(code)
    st.download_button("Download", code, file_name="ZAi-Built-App.html")
