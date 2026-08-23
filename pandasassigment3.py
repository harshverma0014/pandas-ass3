import pandas as pd


# q1

claims=pd.read_csv("D:/pythonnnnn/pandasass3/ppt/claims.csv")
cust=pd.read_csv("D:/pythonnnnn/pandasass3/ppt/cust_demographics.csv")

claims_cust=pd.merge(claims,cust,left_on="customer_id",right_on="CUST_ID")
# print(claims_cust)



# q2

# claims_cust["claim_date"]=pd.to_datetime(claims_cust["claim_date"],format="mixed")
# claims_cust["DateOfBirth"]=pd.to_datetime(claims_cust["DateOfBirth"],format="mixed")
# print(claims_cust.dtypes)


# q3

# claims_cust['claim_amount']=pd.to_numeric(claims_cust['claim_amount'].str.replace("$",""))


# q4

# claims_cust['alert_flag']=0
# claims_cust.loc[(claims_cust['claim_type']=="Injury only")&(claims_cust['police_report']=='No'),"alert_flag"]=1
# print(claims_cust[["claim_type", "police_report", "alert_flag"]].head(10))

# q5

# claims_cust=claims_cust.sort_values('claim_date',ascending=False)
# claims_cust=claims_cust.drop_duplicates(subset="customer_id")
# print(claims_cust)


# q6


# claims_cust["claim_amount"] = claims_cust["claim_amount"].fillna(
#     claims_cust["claim_amount"].mean()
# )

# claims_cust["total_policy_claims"] = claims_cust["total_policy_claims"].fillna(
#     claims_cust["total_policy_claims"].mean()
# )

# print(claims_cust.isnull().sum())



# q6

# claims_cust['claim_amount']=pd.to_numeric(claims_cust['claim_amount'].str.replace("$",""))
# claims_cust["claim_amount"] = claims_cust["claim_amount"].fillna(
#     claims_cust["claim_amount"].mean()
# )

# claims_cust["total_policy_claims"] = claims_cust["total_policy_claims"].fillna(
#     claims_cust["total_policy_claims"].mean()
# )

# print(claims_cust.isnull().sum())






# q7

# datetoday=pd.Timestamp.today()
# claims_cust["DateOfBirth"]=pd.to_datetime(claims_cust["DateOfBirth"],format="mixed")

# # print(datetoday)
# claims_cust['Age']=((datetoday-claims_cust['DateOfBirth']).dt.days//365)

# claims_cust.loc[claims_cust["Age"]<18,"Age_group"]="childern"

# claims_cust.loc[(claims_cust["Age"]>=18)&(claims_cust["Age"]<30),"Age_group"]="youth"

# claims_cust.loc[(claims_cust["Age"]>=30)&(claims_cust["Age"]<60),"Age_group"]="adult"

# claims_cust.loc[(claims_cust["Age"]>=60),"Age_group"]="senior"
# print(claims_cust['Age_group'])


# q8

# claims_cust['claim_amount']=pd.to_numeric(claims_cust['claim_amount'].str.replace("$","",regex=False))
# data=claims_cust.groupby("Segment")["claim_amount"].mean()
# print(data)

# q9
# claims_cust['claim_amount']=pd.to_numeric(claims_cust['claim_amount'].str.replace("$","",regex=False),errors="coerce")
# claims_cust["claim_date"]=pd.to_datetime(claims_cust['claim_date'],format="mixed",errors="coerce")
# data=claims_cust.loc[claims_cust['claim_date'] <= pd.Timestamp("2018-09-11")]
# res=data.groupby('incident_cause')["claim_amount"].sum()
# print(res)


# q10

# data=claims_cust.loc[(claims_cust['State'].isin(['TX','DE','AK']))&(claims_cust['incident_cause'].isin(['Driver error','Other driver error']))&(claims_cust['Age_group']=='adult')]
# print(data['customer_id'].count())

# q11

import matplotlib.pyplot as plt
# claims_cust['claim_amount']=pd.to_numeric(claims_cust['claim_amount'].str.replace("$","",regex=False),errors="coerce")

# data=claims_cust.groupby(["gender",'Segment'])["claim_amount"].sum()
# plt.pie(data,autopct='%.1f%%')
# plt.show()

# print(claims_cust.columns)


# q12
# data=claims_cust[claims_cust["incident_cause"].isin(["Driver error",'Other driver error'])]
# res=data.groupby("gender")["customer_id"].count()
# res.plot(kind='bar')
# plt.xlabel("Gender")
# plt.ylabel("Number of Claims")
# plt.title("Driver Related Claims by Gender")
# plt.show()


# q13
# data=claims_cust[claims_cust["fraudulent"]=="Yes"]
# res=data.groupby("Age_group")['customer_id'].count()
# res.plot(kind='bar')
# plt.show()


# q14]
claims_cust['claim_amount']=pd.to_numeric(claims_cust['claim_amount'].str.replace("$","",regex=False),errors="coerce")

claims_cust["claim_date"]=pd.to_datetime(claims_cust['claim_date'],format="mixed",errors="coerce")
claims_cust['Month']=claims_cust['claim_date'].dt.month_name()
data=claims_cust.groupby('Month')['claim_amount'].sum()

rein=['January','February','March','April','May','June','July','August','September','October','November','December']
data=data.reindex(rein)
data.plot(kind="bar")
plt.xlabel("Month")
plt.ylabel("Total Claim Amount")
plt.title("Monthly Trend of Total Claim Amount")
plt.xticks(rotation=45)
plt.show()


# q15


# data=claims_cust.groupby(["fraudulent",'Age_group',"gender"])["claim_amount"].mean()
# print(data)

