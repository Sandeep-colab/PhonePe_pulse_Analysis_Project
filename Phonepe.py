import streamlit as st
from streamlit_option_menu import option_menu
import psycopg2
import pandas as pd
import plotly.express as px
import json
import requests
from PIL import Image


st.set_page_config(page_title="PhonePe Data Visualization", layout="wide")
st.title("PHONEPE DATA VISUALIZATION AND EXPLORATION")

# data frame creation

import psycopg2

# SQL connection
mydb = psycopg2.connect(
    host="localhost",
    user="postgres",
    port="5432",
    database="Phonepe_data",
    password="Sandeep"
)

cursor = mydb.cursor()


# aggregated_insurance_df
cursor.execute("SELECT * FROM aggregated_insurance")
mydb.commit()
table1 = cursor.fetchall()

Aggre_insurance = pd.DataFrame(table1, columns=("States", "Years", "Quarter", "Transaction_Type",
                                                 "Transaction_Count", "Transaction_Amount"))

# aggregated_transaction_df
cursor.execute("SELECT * FROM aggregated_transaction")
mydb.commit()
table2 = cursor.fetchall()

Aggre_transaction = pd.DataFrame(table2, columns=("States", "Years", "Quarter", "Transaction_Type",
                                                 "Transaction_Count", "Transaction_Amount"))

# aggregated_user_df
cursor.execute("SELECT * FROM aggregated_user")
mydb.commit()
table3 = cursor.fetchall()

Aggre_user = pd.DataFrame(table3, columns=("States", "Years", "Quarter", "Brands",
                                                 "Transaction_Count", "percentage"))

# map_insurance_df
cursor.execute("SELECT * FROM map_insurance")
mydb.commit()
table4 = cursor.fetchall()

map_insurance = pd.DataFrame(table4, columns=("States", "Years", "Quarter", "Districts",
                                                 "Transaction_Count", "Transaction_Amount"))

# map_transaction_df
cursor.execute("SELECT * FROM map_transaction")
mydb.commit()
table5 = cursor.fetchall()

map_transaction = pd.DataFrame(table5, columns=("States", "Years", "Quarter", "Districts",
                                                 "Transaction_Count", "Transaction_Amount"))


# map_user_df
cursor.execute("SELECT * FROM map_user")
mydb.commit()
table6 = cursor.fetchall()

map_user = pd.DataFrame(table6, columns=("States", "Years", "Quarter", "Districts",
                                                 "RegisteredUsers", "AppOpens"))



# Top_insurance_df
cursor.execute("SELECT * FROM top_insurance")
mydb.commit()
table7 = cursor.fetchall()

top_insurance = pd.DataFrame(table7, columns=("States", "Years", "Quarter", "Pincodes",
                                                 "Transaction_Count", "Transaction_Amount"))


# Top_transaction_df
cursor.execute("SELECT * FROM top_transaction")
mydb.commit()
table8 = cursor.fetchall()

top_transaction = pd.DataFrame(table8, columns=("States", "Years", "Quarter", "Pincodes",
                                                 "Transaction_Count", "Transaction_Amount"))


# Top_user_df
cursor.execute("SELECT * FROM top_user")
mydb.commit()
table9 = cursor.fetchall()

top_user = pd.DataFrame(table9, columns=("States", "Years", "Quarter", "Pincodes","RegisteredUsers"))


def Transaction_amount_count_Y(df, year):

    tacy = df[df["Years"] == year]
    tacy.reset_index(drop=True, inplace=True)

    tacyg = tacy.groupby("States")[["Transaction_Count","Transaction_Amount"]].sum()
    tacyg.reset_index(inplace=True)

    col1,col2 = st.columns(2)
    with col1:

        fig_amount = px.bar(tacyg, x="States", y="Transaction_Amount", title=f"{year} TRANSACTION AMOUNT",
                            color_discrete_sequence=px.colors.sequential.Aggrnyl,height=350,width=300)

        st.plotly_chart(fig_amount)


    
    with col2:
        fig_count = px.bar(tacyg, x="States", y="Transaction_Count", title=f"{year} TRANSACTION COUNT",
                            color_discrete_sequence=px.colors.sequential.Bluered_r,height=350,width=300)

        st.plotly_chart(fig_count)

    col1,col2 = st.columns(2)
    
    with col1:
        url = "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"

        response = requests.get(url)
        data1 = json.loads(response.content)

        states_name = []

        for feature in data1["features"]:
            states_name.append(feature["properties"]["ST_NM"])

        states_name.sort()

        fig_india_1 = px.choropleth(tacyg, geojson=data1, locations="States", featureidkey= "properties.ST_NM",
                                    color= "Transaction_Amount", color_continuous_scale= "Rainbow",
                                    range_color=(tacyg["Transaction_Amount"].min(), tacyg["Transaction_Amount"].max()),
                                    hover_name= "States", title = f"{year} TRANSACTION AMOUNT", fitbounds= "locations",
                                    height= 600, width= 600)
        fig_india_1.update_geos(visible=False)
        
        st.plotly_chart(fig_india_1)


    with col2:

        fig_india_2 = px.choropleth(tacyg, geojson=data1, locations="States", featureidkey= "properties.ST_NM",
                                    color= "Transaction_Count", color_continuous_scale= "Rainbow",
                                    range_color=(tacyg["Transaction_Count"].min(), tacyg["Transaction_Count"].max()),
                                    hover_name= "States", title = f"{year} TRANSACTION COUNT", fitbounds= "locations",
                                    height= 600, width= 600)
        fig_india_2.update_geos(visible=False)
        
        st.plotly_chart(fig_india_2)

    return tacy


def Transaction_amount_count_Y_Q(df, quarter):

    tacy = df[df["Quarter"] == quarter]
    tacy.reset_index(drop=True, inplace=True)

    tacyg = tacy.groupby("States")[["Transaction_Count","Transaction_Amount"]].sum()
    tacyg.reset_index(inplace=True)

    col1,col2 = st.columns(2)

    with col1:
        fig_amount = px.bar(tacyg, x="States", y="Transaction_Amount", title=f"{tacy["Years"].min()} YEAR {quarter} QUARTER TRANSACTION AMOUNT",
                            color_discrete_sequence=px.colors.sequential.Aggrnyl,height=350, width=300)

        st.plotly_chart(fig_amount)

    with col2:
        fig_count = px.bar(tacyg, x="States", y="Transaction_Count", title=f"{tacy["Years"].min()} YEAR {quarter} QUARTER TRANSACTION COUNT",
                            color_discrete_sequence=px.colors.sequential.Bluered_r,height=350,width=300)

        st.plotly_chart(fig_count)

    col1,col2 = st.columns(2)

    with col1:
        url = "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"

        response = requests.get(url)
        data1 = json.loads(response.content)

        states_name = []

        for feature in data1["features"]:
            states_name.append(feature["properties"]["ST_NM"])

        states_name.sort()

        fig_india_1 = px.choropleth(tacyg, geojson=data1, locations="States", featureidkey= "properties.ST_NM",
                                    color= "Transaction_Amount", color_continuous_scale= "Rainbow",
                                    range_color=(tacyg["Transaction_Amount"].min(), tacyg["Transaction_Amount"].max()),
                                    hover_name= "States", title = f"{tacy["Years"].min()} YEAR {quarter} QUARTER TRANSACTION AMOUNT", fitbounds= "locations",
                                    height= 600, width= 600)
        fig_india_1.update_geos(visible=False)
        
        st.plotly_chart(fig_india_1)


    with col2:
        fig_india_2 = px.choropleth(tacyg, geojson=data1, locations="States", featureidkey= "properties.ST_NM",
                                    color= "Transaction_Count", color_continuous_scale= "Rainbow",
                                    range_color=(tacyg["Transaction_Count"].min(), tacyg["Transaction_Count"].max()),
                                    hover_name= "States", title = f"{tacy["Years"].min()} YEAR {quarter} QUARTER TRANSACTION COUNT", fitbounds= "locations",
                                    height= 600, width= 600)
        fig_india_2.update_geos(visible=False)
        
        st.plotly_chart(fig_india_2)

    return tacy



def Aggre_Tran_Transaction_type(df,state):

    tacy = df[df["States"] == state]
    tacy.reset_index(drop = True, inplace=True)

    tacyg = tacy.groupby("Transaction_Type")[["Transaction_Count","Transaction_Amount"]].sum()
    tacyg.reset_index(inplace= True)

    col1,col2 = st.columns(2)
    with col1:

        fig_pie_1 = px.pie(data_frame = tacyg, names= "Transaction_Type", values= "Transaction_Amount",
                        width = 600, title = f"{state.upper()} TRANSACTION AMOUNT", hole=0.5)

        st.plotly_chart(fig_pie_1)
    
    with col2:

        fig_pie_2 = px.pie(data_frame = tacyg, names= "Transaction_Type", values= "Transaction_Count",
                        width = 600, title = f"{state.upper()} TRANSACTION COUNT", hole=0.5)

        st.plotly_chart(fig_pie_2)
    

## Aggregated user Analysis 1

def Aggre_user_plot_1(df,year):
    aguy = df[df["Years"] == year]
    aguy.reset_index(drop=True,inplace= True)

    aguyg = pd.DataFrame(aguy.groupby("Brands")["Transaction_Count"].sum())
    aguyg.reset_index(inplace=True)

    fig_bar_1 = px.bar(aguyg, x="Brands", y="Transaction_Count",title=f"{year} BRANDS AND TRANSACTIONS COUNT",
                    width=1000, color_discrete_sequence= px.colors.sequential.haline_r, hover_name="Brands")

    st.plotly_chart(fig_bar_1)

    return aguy


# Aggre_user_Analysis_2

def Aggre_user_plot_2(df,quarter):
    aguyq = df[df["Quarter"] == quarter]
    aguyq.reset_index(drop=True,inplace= True)

    aguyqg=pd.DataFrame(aguyq.groupby("Brands")["Transaction_Count"].sum())
    aguyqg.reset_index(inplace=True)

    fig_bar_1 = px.bar(aguyqg, x="Brands", y="Transaction_Count",title=f"{quarter} QUARTER, BRANDS AND TRANSACTIONS COUNT",
                        width=1000, color_discrete_sequence= px.colors.sequential.Magenta,hover_name="Brands")

    st.plotly_chart(fig_bar_1)

    return aguyq

# Aggre_user_analysis_3

def Aggre_user_plot_3(df,state):
    auyqs = df[df["States"] == state]
    auyqs.reset_index(drop=True,inplace=True)


    fig_line_1 = px.line(auyqs, x= "Brands",y = "Transaction_Count", hover_data="percentage",
                        title=f"{state.upper()}BRANDS, TRANSACTION COUNT, PERCENTAGE",width=1000,markers=True)

    st.plotly_chart(fig_line_1)


# Map_insurance_District

def Map_insur_Districts(df,state):

    tacy = df[df["States"] == state]
    tacy.reset_index(drop = True, inplace=True)

    tacyg = tacy.groupby("Districts")[["Transaction_Count","Transaction_Amount"]].sum()
    tacyg.reset_index(inplace= True)

    col1,col2 = st.columns(2)
    with col1:

        fig_bar_1 = px.bar(tacyg, x = "Transaction_Amount", y= "Districts", orientation = "h",height= 600,
                        title= f"{state.upper()} STATE DISTRICT AND TRANSACTION AMOUNT", color_discrete_sequence= px.colors.sequential.Mint_r)

        st.plotly_chart(fig_bar_1)

    with col2:
            
        fig_bar_2 = px.bar(tacyg, x = "Transaction_Count", y= "Districts", orientation = "h", height= 600,
                        title= f"{state.upper()} STATE DISTRICT AND TRANSACTION COUNT", color_discrete_sequence= px.colors.sequential.Mint)

        st.plotly_chart(fig_bar_2)

# map user plot 1

def map_user_plot_1(df,year):
    muy = df[df["Years"] == year]
    muy.reset_index(drop=True,inplace= True)

    muyg = muy.groupby("States")[["RegisteredUsers","AppOpens"]].sum()
    muyg.reset_index(inplace=True)

    fig_line_1 = px.line(muyg, x= "States",y = ["RegisteredUsers", "AppOpens"],
                        title=f"{year} REGISTEREDUSERS AND APPOPENS",width=1000,height=800,markers=True)

    st.plotly_chart(fig_line_1)

    return muy

# Map user plot 2
def map_user_plot_2(df, quarter):
    muyq = df[df["Quarter"] == quarter]
    muyq.reset_index(drop=True, inplace=True)

    muyqg = muyq.groupby("States")[["RegisteredUsers","AppOpens"]].sum()
    muyqg.reset_index(inplace=True)

    fig_line_1 = px.line(muyqg, x= "States", y = ["RegisteredUsers","AppOpens"],
                         title= f"{df["Years"].min()} YEAR {quarter} QUARTER REGISTERED USERS AND APPOPENS",width=1000, height=800, markers=True,
                         color_discrete_sequence= px.colors.sequential.Rainbow_r)
    
    st.plotly_chart(fig_line_1)

    return muyq

# map user plot 3

def map_user_plot_3(df, state):
    muyqs = df[df["States"] == state]
    muyqs.reset_index(drop=True,inplace=True)

    col1,col2 = st.columns(2)
    with col1:

        fig_map_user_bar_1 = px.bar(muyqs, x = "RegisteredUsers" ,y = "Districts", orientation="h",
                                    title=f"{state.upper()} REGISTER USERS", height= 800, color_discrete_sequence = px.colors.sequential.Blues)

        st.plotly_chart(fig_map_user_bar_1)
    with col2:
        fig_map_user_bar_2 = px.bar(muyqs, x = "AppOpens" ,y = "Districts", orientation="h",
                                    title=f"{state.upper()} APP OPENS", height= 800, color_discrete_sequence = px.colors.sequential.Blues)

        st.plotly_chart(fig_map_user_bar_2)


# Top insurance plot1

def Top_insurance_plot_1(df, state):
    tiy = df[df["States"] == state]
    tiy.reset_index(drop=True, inplace=True)

    col1,col2 = st.columns(2)
    with col1:
        fig_top_user_bar_1 = px.bar(tiy, x ="Quarter" ,y ="Transaction_Amount",hover_data="Pincodes",
                                    title="TRANSACTION AMOUNT", height= 400, color_discrete_sequence = px.colors.sequential.GnBu_r)

        st.plotly_chart(fig_top_user_bar_1)

    with col2:
        fig_top_user_bar_2 = px.bar(tiy, x ="Quarter" ,y ="Transaction_Count",hover_data="Pincodes",
                                title="TRANSACTION COUNT", height= 400, color_discrete_sequence = px.colors.sequential.Burg_r)

        st.plotly_chart(fig_top_user_bar_2)


# Top user plot 

def top_user_plot_1(df, year):
    tuy = df[df["Years"] == year]
    tuy.reset_index(drop=True, inplace=True)

    tuyg = pd.DataFrame(tuy.groupby(["States","Quarter"])["RegisteredUsers"].sum())
    tuyg.reset_index(inplace=True)

    fig_top_plot_1 = px.bar(tuyg, x= "States", y = "RegisteredUsers",color = "Quarter", width=1000, height= 800,
                            color_discrete_sequence= px.colors.sequential.Burgyl, hover_name="States",
                            title=f"{year} REGISTERED USERS")

    st.plotly_chart(fig_top_plot_1)

    return tuy


# top user plot 2 

def top_user_plot_2(df, state):
    tuys = df[df["States"] == state]
    tuys.reset_index(drop=True, inplace=True)

    fig_top_plot_2 = px.bar(tuys, x = "Quarter", y ="RegisteredUsers", title = "REGISTERD USERS, PINCODES, QUARTER", width= 1000, height=800,
                            color= "RegisteredUsers", hover_data= "Pincodes", color_continuous_scale= px.colors.sequential.Magenta)

    st.plotly_chart(fig_top_plot_2)


# SQL connection

def top_chart_transaction_amount(table_name):
    mydb = psycopg2.connect(
        host="localhost",
        user="postgres",
        port="5432",
        database="Phonepe_data",
        password="Sandeep"
    )


    cursor = mydb.cursor()

    #plot_1

    query1 = f'''SELECT states, SUM(transaction_amount) AS Transaction_amount
                FROM {table_name}
                GROUP BY states
                ORDER BY transaction_amount DESC 
                LIMIT 10 '''


    cursor.execute(query1)

    table_1= cursor.fetchall()
    mydb.commit()

    df_1 = pd.DataFrame(table_1, columns=("States", "Transaction_Amount"))

    col1,col2 = st.columns(2)
    with col1:
            
        fig_amount = px.bar(df_1, x="States", y="Transaction_Amount", title= "TOP 10 TRANSACTION AMOUNT",hover_name= "States",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl, height = 650, width= 600)

        st.plotly_chart(fig_amount)

    #plot_2

    query2 = f'''SELECT states, SUM(transaction_amount) AS Transaction_amount
                FROM {table_name}
                GROUP BY states
                ORDER BY transaction_amount 
                LIMIT 10 '''


    cursor.execute(query2)

    table_2= cursor.fetchall()
    mydb.commit()

    df_2 = pd.DataFrame(table_2, columns=("States", "Transaction_Amount"))

    with col2:
        fig_amount_2 = px.bar(df_2, x="States", y="Transaction_Amount", title= "LAST 10 TRANSACTION AMOUNT",hover_name= "States",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl_r, height = 650, width= 600)

        st.plotly_chart(fig_amount_2)



    #plot_3

    query3 = f'''SELECT states, AVG(transaction_amount) AS Transaction_amount
                FROM {table_name}
                GROUP BY states
                ORDER BY transaction_amount 
                '''


    cursor.execute(query3)

    table_3= cursor.fetchall()
    mydb.commit()

    df_3 = pd.DataFrame(table_3, columns=("States", "Transaction_Amount"))


    fig_amount_3 = px.bar(df_3, y="States", x="Transaction_Amount", title= "AVERAGE OF TRANSACTION AMOUNT",hover_name= "States",orientation="h",
                        color_discrete_sequence= px.colors.sequential.algae_r, height = 800, width= 1000)

    st.plotly_chart(fig_amount_3)


# SQL connection

def top_chart_transaction_count(table_name):
    mydb = psycopg2.connect(
        host="localhost",
        user="postgres",
        port="5432",
        database="Phonepe_data",
        password="Sandeep"
    )


    cursor = mydb.cursor()

    #plot_1

    query1 = f'''SELECT states, SUM(transaction_count) AS transaction_count
                FROM {table_name}
                GROUP BY states
                ORDER BY transaction_count DESC 
                LIMIT 10 '''


    cursor.execute(query1)

    table_1= cursor.fetchall()
    mydb.commit()

    df_1 = pd.DataFrame(table_1, columns=("States", "Transaction_Count"))

    col1,col2 = st.columns(2)
    with col1:
        fig_amount = px.bar(df_1, x="States", y="Transaction_Count", title= "TOP 10 TRANSACTION COUNT",hover_name= "States",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl, height = 650, width= 600)

        st.plotly_chart(fig_amount)

    #plot_2

    query2 = f'''SELECT states, SUM(transaction_count) AS Transaction_count
                FROM {table_name}
                GROUP BY states
                ORDER BY Transaction_count 
                LIMIT 10 '''


    cursor.execute(query2)

    table_2= cursor.fetchall()
    mydb.commit()

    df_2 = pd.DataFrame(table_2, columns=("States", "Transaction_Count"))

    with col2:
        fig_amount_2 = px.bar(df_2, x="States", y="Transaction_Count", title= "LAST 10 TRANSACTION COUNT",hover_name= "States",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl_r, height = 650, width= 600)

        st.plotly_chart(fig_amount_2)



    #plot_3

    query3 = f'''SELECT states, AVG(transaction_count) AS Transaction_Count
                FROM {table_name}
                GROUP BY states
                ORDER BY transaction_count
                '''


    cursor.execute(query3)

    table_3= cursor.fetchall()
    mydb.commit()

    df_3 = pd.DataFrame(table_3, columns=("States", "Transaction_Count"))


    fig_amount_3 = px.bar(df_3, y="States", x="Transaction_Count", title= "AVERAGE OF TRANSACTION COUNT",hover_name= "States",orientation="h",
                        color_discrete_sequence= px.colors.sequential.algae_r, height = 800, width= 1000)

    st.plotly_chart(fig_amount_3)


# SQL connection

def top_chart_registered_user(table_name, state):
    mydb = psycopg2.connect(
        host="localhost",
        user="postgres",
        port="5432",
        database="Phonepe_data",
        password="Sandeep"
    )


    cursor = mydb.cursor()

    #plot_1

    query1 = f'''SELECT districts, SUM(registeredusers) AS registeredusers
                FROM  {table_name}
                WHERE states = '{state}'
                GROUP BY districts
                ORDER BY registeredusers DESC
                LIMIT 10 '''


    cursor.execute(query1)

    table_1= cursor.fetchall()
    mydb.commit()

    df_1 = pd.DataFrame(table_1, columns=("districts", "registeredusers"))

    col1,col2 = st.columns(2)
    with col1:
        fig_amount = px.bar(df_1, x="districts", y="registeredusers", title= "TOP 10 OF REGISTERED USER",hover_name= "districts",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl, height = 650, width= 600)

        st.plotly_chart(fig_amount)

    #plot_2

    query2 = f'''SELECT districts, SUM(registeredusers) AS registeredusers
                FROM  {table_name}
                WHERE states = '{state}'
                GROUP BY districts
                ORDER BY registeredusers 
                LIMIT 10'''


    cursor.execute(query2)

    table_2= cursor.fetchall()
    mydb.commit()

    df_2 = pd.DataFrame(table_2, columns=("districts", "registeredusers"))

    with col2:
        fig_amount_2 = px.bar(df_2, x="districts", y="registeredusers", title= "LAST 10 OF REGISTERED USER",hover_name= "districts",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl_r, height = 650, width= 600)

        st.plotly_chart(fig_amount_2)



    #plot_3

    query3 = f'''SELECT districts, AVG(registeredusers) AS registeredusers
                FROM  {table_name}
                WHERE states = '{state}'
                GROUP BY districts
                ORDER BY registeredusers  
                '''


    cursor.execute(query3)

    table_3= cursor.fetchall()
    mydb.commit()

    df_3 = pd.DataFrame(table_3, columns=("districts", "registeredusers"))


    fig_amount_3 = px.bar(df_3, y="districts", x="registeredusers", title= "AVERAGE OF USER",hover_name= "districts",orientation="h",
                        color_discrete_sequence= px.colors.sequential.algae_r, height = 800, width= 1000)

    st.plotly_chart(fig_amount_3)



# SQL connection

def top_chart_appopens_user(table_name, state):
    mydb = psycopg2.connect(
        host="localhost",
        user="postgres",
        port="5432",
        database="Phonepe_data",
        password="Sandeep"
    )


    cursor = mydb.cursor()

    #plot_1

    query1 = f'''SELECT districts, SUM(appopens) AS appopens
                FROM  {table_name}
                WHERE states = '{state}'
                GROUP BY districts
                ORDER BY appopens DESC
                LIMIT 10 '''


    cursor.execute(query1)

    table_1= cursor.fetchall()
    mydb.commit()

    df_1 = pd.DataFrame(table_1, columns=("districts", "appopens"))

    col1,col2 = st.columns(2)
    with col1:

        fig_amount = px.bar(df_1, x="districts", y="appopens", title= "TOP 10 OF APP OPENS",hover_name= "districts",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl, height = 650, width= 600)

        st.plotly_chart(fig_amount)

    #plot_2

    query2 = f'''SELECT districts, SUM(appopens) AS appopens
                FROM  {table_name}
                WHERE states = '{state}'
                GROUP BY districts
                ORDER BY appopens 
                LIMIT 10'''


    cursor.execute(query2)

    table_2= cursor.fetchall()
    mydb.commit()

    df_2 = pd.DataFrame(table_2, columns=("districts", "appopens"))

    with col2:
        fig_amount_2 = px.bar(df_2, x="districts", y="appopens", title= "LAST 10 OF APPA OPENS",hover_name= "districts",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl_r, height = 650, width= 600)

        st.plotly_chart(fig_amount_2)



    #plot_3

    query3 = f'''SELECT districts, AVG(appopens) AS appopens
                FROM  {table_name}
                WHERE states = '{state}'
                GROUP BY districts
                ORDER BY appopens  
                '''


    cursor.execute(query3)

    table_3= cursor.fetchall()
    mydb.commit()

    df_3 = pd.DataFrame(table_3, columns=("districts", "appopens"))


    fig_amount_3 = px.bar(df_3, y="districts", x="appopens", title= "AVERAGE OF USER",hover_name= "districts",orientation="h",
                        color_discrete_sequence= px.colors.sequential.algae_r, height = 800, width= 1000)

    st.plotly_chart(fig_amount_3)


# SQL connection

def top_chart_(table_name):
    mydb = psycopg2.connect(
        host="localhost",
        user="postgres",
        port="5432",
        database="Phonepe_data",
        password="Sandeep"
    )


    cursor = mydb.cursor()

    #plot_1

    query1 = f'''SELECT states,SUM(registeredusers) AS registeredusers
                FROM {table_name}
                GROUP BY states
                ORDER BY registeredusers DESC
                LIMIT 10'''


    cursor.execute(query1)

    table_1= cursor.fetchall()
    mydb.commit()

    df_1 = pd.DataFrame(table_1, columns=("states", "registeredusers"))

    col1,col2 = st.columns(2)
    with col1:
        fig_amount = px.bar(df_1, x="states", y="registeredusers", title= "TOP 10 OF REGISTERED USERS",hover_name= "states",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl, height = 650, width= 600)

        st.plotly_chart(fig_amount)

    #plot_2

    query2 = f'''SELECT states,SUM(registeredusers) AS registeredusers
                FROM {table_name}
                GROUP BY states
                ORDER BY registeredusers 
                LIMIT 10''' 


    cursor.execute(query2)

    table_2= cursor.fetchall()
    mydb.commit()

    df_2 = pd.DataFrame(table_2, columns=("states", "registeredusers"))

    with col2:
        fig_amount_2 = px.bar(df_2, x="states", y="registeredusers", title= "LAST 10 OF REGISTERED USERS",hover_name= "states",
                            color_discrete_sequence= px.colors.sequential.Aggrnyl_r, height = 650, width= 600)

        st.plotly_chart(fig_amount_2)



    #plot_3

    query3 = f'''SELECT states,AVG(registeredusers) AS registeredusers
                FROM {table_name}
                GROUP BY states
                ORDER BY registereduserS
                '''


    cursor.execute(query3)

    table_3= cursor.fetchall()
    mydb.commit()

    df_3 = pd.DataFrame(table_3, columns=("states", "registeredusers"))


    fig_amount_3 = px.bar(df_3, y="states", x="registeredusers", title= "AVERAGE OF USER",hover_name= "states",orientation="h",
                        color_discrete_sequence= px.colors.sequential.algae_r, height = 800, width= 1000)

    st.plotly_chart(fig_amount_3)




# Streamlit part 

with st.sidebar:

    select = option_menu("Main Menu", ["HOME", "DATA EXPLORATION", "TOP CHARTS"])


if select == "HOME":
    col1,col2= st.columns(2)

    with col1:
        st.header("PHONEPE")
        st.subheader("INDIA'S BEST TRANSACTION APP")
        st.markdown("PhonePe  is an Indian digital payments and financial technology company")
        st.write("****FEATURES****")
        st.write("****Credit & Debit card linking****")
        st.write("****Bank Balance check****")
        st.write("****Money Storage****")
        st.write("****PIN Authorization****")
        st.download_button("DOWNLOAD THE APP NOW", "https://www.phonepe.com/app-download/")
    with col2:
        st.image(Image.open(r"S:\Project Files\New folder\images\phonepe.png"),width= 600)

    
    col3,col4= st.columns(2)
    
    with col3:
        st.image(Image.open(r"S:\Project Files\New folder\images\Phonepe1.png"),width=600)

    with col4:
        st.write("****Easy Transactions****")
        st.write("****One App For All Your Payments****")
        st.write("****Your Bank Account Is All You Need****")
        st.write("****Multiple Payment Modes****")
        st.write("****PhonePe Merchants****")
        st.write("****Multiple Ways To Pay****")
        st.write("****1.Direct Transfer & More****")
        st.write("****2.QR Code****")
        st.write("****Earn Great Rewards****")



elif select == "DATA EXPLORATION":

    tab1, tab2, tab3 = st.tabs(["Aggregated Analysis", "Map Analysis", "Top Analysis"])

    with tab1:

        method = st.radio("Select The Method",["Insurance Analysis", "Transaction Analysis", "User Analysis"])

        if method == "Insurance Analysis":

            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year_ag",Aggre_insurance["Years"].min(),Aggre_insurance["Years"].max(),Aggre_insurance["Years"].min())
            tac_Y = Transaction_amount_count_Y(Aggre_insurance,years)

            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter",tac_Y["Quarter"].min(),tac_Y["Quarter"].max(),tac_Y["Quarter"].min())
            Transaction_amount_count_Y_Q(tac_Y, quarters)

        elif method == "Transaction Analysis":
            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year",Aggre_transaction["Years"].min(),Aggre_transaction["Years"].max(),Aggre_transaction["Years"].max())
            Aggre_tran_tac_Y = Transaction_amount_count_Y(Aggre_transaction,years)

            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State", Aggre_tran_tac_Y["States"].unique())
            Aggre_Tran_Transaction_type(Aggre_tran_tac_Y,states)

            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter",Aggre_tran_tac_Y["Quarter"].min(),Aggre_tran_tac_Y["Quarter"].max(),Aggre_tran_tac_Y["Quarter"].min())
            Aggre_tran_tac_Y_Q = Transaction_amount_count_Y_Q(Aggre_tran_tac_Y, quarters)

            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State_Ty", Aggre_tran_tac_Y_Q["States"].unique())
            Aggre_Tran_Transaction_type(Aggre_tran_tac_Y_Q,states)


         
        elif method == "User Analysis":
            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year",Aggre_user["Years"].min(),Aggre_user["Years"].max(),Aggre_user["Years"].min())
            Aggre_user_Y = Aggre_user_plot_1(Aggre_user, years)

            col1, col2 = st.columns(2)
            with col1:
                unique_quarters = Aggre_user_Y["Quarter"].unique()
                if len(unique_quarters) > 1:
                    quarters = st.slider(
                        "Select The Quarter",
                        int(Aggre_user_Y["Quarter"].min()),
                        int(Aggre_user_Y["Quarter"].max()),
                        int(Aggre_user_Y["Quarter"].min())
                    )
                else:
                    quarters = int(unique_quarters[0])
                    st.info(f"Only one quarter available: {quarters}")

            Aggre_user_Y_Q = Aggre_user_plot_2(Aggre_user_Y, quarters)


            col1,col2 = st.columns(2)
            with col1:
                states = st.selectbox("Select The State", Aggre_user_Y_Q["States"].unique())
            Aggre_user_plot_3(Aggre_user_Y_Q,states)


            
    
    with tab2:

        method2 = st.radio("Select The Method",["Map Insurance", "Map Transaction", "Map User"])

        if method2 == "Map Insurance":

            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year_mi",map_insurance["Years"].min(),map_insurance["Years"].max(),map_insurance["Years"].max(),)
            Map_insur_tac_Y = Transaction_amount_count_Y(map_insurance,years)

            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State_mi", Map_insur_tac_Y["States"].unique())
            Map_insur_Districts(Map_insur_tac_Y,states)

            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter_mi",Map_insur_tac_Y["Quarter"].min(),Map_insur_tac_Y["Quarter"].max(),Map_insur_tac_Y["Quarter"].min())
            Map_Insur_tac_Y_Q = Transaction_amount_count_Y_Q(Map_insur_tac_Y, quarters)


            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State_Ti", Map_Insur_tac_Y_Q["States"].unique())
            Map_insur_Districts(Map_Insur_tac_Y_Q,states)


        
        elif method2 == "Map Transaction":
            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year_mt",map_transaction["Years"].min(),map_transaction["Years"].max(),map_transaction["Years"].min())
            Map_tran_tac_Y = Transaction_amount_count_Y(map_transaction,years)

            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State_mt", Map_tran_tac_Y["States"].unique())
            Map_insur_Districts(Map_tran_tac_Y,states)

            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter_mt",Map_tran_tac_Y["Quarter"].min(),Map_tran_tac_Y["Quarter"].max(),Map_tran_tac_Y["Quarter"].min())
            Map_tran_tac_Y_Q = Transaction_amount_count_Y_Q(Map_tran_tac_Y, quarters)

            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State_Type", Map_tran_tac_Y_Q["States"].unique())
            Map_insur_Districts(Map_tran_tac_Y_Q,states)

        
        elif method2 == "Map User":
            
            col1,col2 = st.columns(2)
            
            with col1:
                 
                 years = st.slider("Select The Year_mu",map_user["Years"].min(),map_user["Years"].max(),map_user["Years"].min())
            Map_user_Y = map_user_plot_1(map_user,years)

            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter_mu",Map_user_Y["Quarter"].min(),Map_user_Y["Quarter"].max(),Map_user_Y["Quarter"].min())
            Map_user_Y_Q = map_user_plot_2(Map_user_Y, quarters)

            col1,col2 = st.columns(2)

            with col1:
                states = st.selectbox("Select The State_Type", Map_user_Y_Q["States"].unique())
            map_user_plot_3(Map_user_Y_Q,states)

    
    with tab3:

        method3 = st.radio("Select The Method",["Top Insurance", "Top Transaction", "Top User"])

        if method3 == "Top Insurance":
            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year_Ti",top_insurance["Years"].min(),top_insurance["Years"].max(),top_insurance["Years"].min())
            Top_insur_tac_Y = Transaction_amount_count_Y(top_insurance,years)

            col1,col2 = st.columns(2)
            with col1:

                states = st.selectbox("Select The States_Ti", Top_insur_tac_Y["States"].unique())
            Top_insurance_plot_1(Top_insur_tac_Y, states)


            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter_mu",Top_insur_tac_Y["Quarter"].min(),Top_insur_tac_Y["Quarter"].max(),Top_insur_tac_Y["Quarter"].min())
            Top_insur_Y_Q = Transaction_amount_count_Y_Q(Top_insur_tac_Y, quarters)

        
        elif method3 == "Top Transaction":
            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year_Ti",top_transaction["Years"].min(),top_transaction["Years"].max(),top_transaction["Years"].min())
            Top_tran_tac_Y = Transaction_amount_count_Y(top_transaction,years)

            col1,col2 = st.columns(2)
            with col1:

                states = st.selectbox("Select The States_Ti", Top_tran_tac_Y["States"].unique())
            Top_insurance_plot_1(Top_tran_tac_Y, states)


            col1,col2 = st.columns(2)
            with col1:

                quarters = st.slider("Select The Quarter_mi",Top_tran_tac_Y["Quarter"].min(),Top_tran_tac_Y["Quarter"].max(),Top_tran_tac_Y["Quarter"].min())
            Top_tran_Y_Q = Transaction_amount_count_Y_Q(Top_tran_tac_Y, quarters)


        elif method3 == "Top User":

            col1,col2 = st.columns(2)
            with col1:

                years = st.slider("Select The Year_Ti",top_user["Years"].min(),top_user["Years"].max(),top_user["Years"].min())
            Top_user_Y = top_user_plot_1(top_user,years)


            col1,col2 = st.columns(2)
            with col1:

                states = st.selectbox("Select The States_Ti", Top_user_Y["States"].unique())
            top_user_plot_2(Top_user_Y, states)


            


elif select == "TOP CHARTS":
    

    question = st.selectbox("Select the Question",("1. Transaction Amount and Count of Aggregated Insurance",
                                                   "2. Transaction Amount and Count of Map Insurance",
                                                   "3. Transaction Amount and Count of TOp Insurance",
                                                   "4. Transaction Amount and Count of Aggregated Transaction",
                                                   "5. Transaction Amount and Count of MAP Transaction",
                                                   "6. Transaction Amount and Count of TOP Transaction",
                                                   "7. Transaction Count of Aggregated User",
                                                   "8. Registered users and Map user",
                                                   "9. App opens of Map User",
                                                   "10. Registered users of Top Users"
                                                   ))


    if question == "1. Transaction Amount and Count of Aggregated Insurance":
        

        st.subheader("TRANSACTION AMOUNT")
        top_chart_transaction_amount("aggregated_insurance")
        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("aggregated_insurance")

    elif question == "2. Transaction Amount and Count of Map Insurance":
        

        st.subheader("TRANSACTION AMOUNT")
        top_chart_transaction_amount("map_insurance")
        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("map_insurance")

    elif question == "3. Transaction Amount and Count of TOp Insurance":
        

        st.subheader("TRANSACTION AMOUNT")
        top_chart_transaction_amount("top_insurance")
        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("top_insurance")

    elif question == "4. Transaction Amount and Count of Aggregated Transaction":
    

        st.subheader("TRANSACTION AMOUNT")
        top_chart_transaction_amount("aggregated_transaction")
        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("aggregated_transaction")

    elif question == "5. Transaction Amount and Count of MAP Transaction":
    

        st.subheader("TRANSACTION AMOUNT")
        top_chart_transaction_amount("map_transaction")
        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("map_transaction")
    

    elif question == "6. Transaction Amount and Count of TOP Transaction":
    

        st.subheader("TRANSACTION AMOUNT")
        top_chart_transaction_amount("top_transaction")
        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("top_transaction")

    elif question == "7. Transaction Count of Aggregated User":
    

        st.subheader("TRANSACTION COUNT")
        top_chart_transaction_count("aggregated_user")

    elif question == "8. Registered users and Map user":

        states = st.selectbox("Select the States",map_user["States"].unique())

        st.subheader("REGISTERED USERS")

        top_chart_registered_user("map_user", states)
        

    elif question == "9. App opens of Map User":

        states = st.selectbox("Select the States",map_user["States"].unique())

        st.subheader("APP OPENS")

        top_chart_appopens_user("map_user", states)
    
    elif question == "10. Registered users of Top Users":

        st.subheader("REGISTERED USERS")
        top_chart_("top_user")
