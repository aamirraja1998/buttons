import streamlit

button1_clicked = streamlit.button("Button1")
button2_clicked = streamlit.button("Button2")
button3_clicked = streamlit.button("Button3")
button4_clicked = streamlit.button("Button4")
button5_clicked = streamlit.button("Button5")

add_sidebar = streamlit.sidebar.selectbox("These are the buttons", ("Select me", "Select 2"))

if button1_clicked == True:
    streamlit.image("trump.png")
    streamlit.write("You clicked button 1!")

if button2_clicked == True:
    streamlit.video("https://youtu.be/kqtD5dpn9C8")
    streamlit.write("You clicked button 2!") 

if button3_clicked == True:
    streamlit.map()
    streamlit.write("You clicked button 3!") 

if button4_clicked == True:
    streamlit.video("https://youtu.be/kqtD5dpn9C8")
    streamlit.camera_input("You clicked button 4!") 

if button5_clicked == True:
    streamlit.write("You clicked button 5!") 
    file = streamlit.file_uploader("Insert an image")
    

    