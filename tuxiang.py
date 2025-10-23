import streamlit as st

st.set_page_config(page_title='三丽鸥', page_icon='💭')



images = [
    {
       'url':'https://thetoyinsider.com/wp-content/uploads/2023/05/JazwaresSanrio_HelloKittyandFriends-jpg.webp',
       'parm':'三丽鸥'
     },
    {
       'url':'https://cdn.wallpapersafari.com/28/24/rOgQTf.jpg',
       'parm':'hello kitty'
     },
             
    {
       'url':'https://coloringpagesonly.com/wp-content/uploads/2022/11/Hello-Kitty-coloring-sheet.png',
       'parm':'hello kitty'
     }
          ]

if'ind' not in st.session_state:
    st.session_state['ind']=0

def nextImg():
   st.session_state['ind']=(st.session_state['ind']+1)%len(images)
def nextimg():
   st.session_state['ind']=(st.session_state['ind']-1)%len(images)

st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])

c1,c2=st.columns(2)

with c1:
     st.button('上一张',on_click=nextImg,use_container_width=True)
with c2:
     st.button('下一张',on_click=nextimg)

