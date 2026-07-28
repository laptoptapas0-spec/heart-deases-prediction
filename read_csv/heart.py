# load  the data set 
import pandas as pd
df=pd.read_csv(r"C:\Users\HP\Desktop\project\heart_disease_data.csv")
#  drop the education column as it is not required
df1=df.drop(columns=['education'])
#drop all the rows with nan
df2=df1.dropna()
#  drop  current smoker  and diabp
df3=df2.drop(columns=['currentSmoker','diaBP'])
#  sysbp and prevalenthyp has  high corelation  so select only one
df4=df3.drop(columns=['prevalentHyp'])
#  separate  input  and output 
X=df4.drop(columns=['TenYearCHD'])
Y=df4['TenYearCHD']
# split  the data  into 2 parts . one part for training (80%)  and other part
#for testing(20%)
from sklearn.model_selection import train_test_split
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=5)
###  apply  random forest
from sklearn.ensemble import RandomForestClassifier
R=RandomForestClassifier(random_state=26)
# train the model
R.fit(X_train,Y_train)
# test  the model
Y_pred_rf=R.predict(X_test)
# find accuracy
from sklearn.metrics import accuracy_score 
acc_rf=accuracy_score(Y_test,Y_pred_rf)
acc_rf=round(acc_rf*100,2)
print("accurcay of random forest model is",acc_rf,"%")

##################################################################
from tkinter import *
import tkinter.messagebox as m
def best():
    m.showinfo(title='BEST MODEL',message="Random Forest with accuracy 87.75%")
def submit():
    sex=int(Esex.get())
    age=int(Eage.get())
    cig=float(Ecig.get())
    bpmd=float(Ebpmd.get())
    stroke=int(Estroke.get())
    diabetes=int(Ediabetes.get())
    totchol=float(Etotchol.get())
    sysbp=float(Esysbp.get())
    bmi=float(Ebmi.get())
    heartrate=float(Eheartrate.get())
    glu=float(Eglu.get())
    result=R.predict([[sex,age,cig,bpmd,stroke,diabetes,totchol,sysbp,bmi,heartrate,glu]])
    #print(result)
    if result[0]==0:
        msg="U may suffer  from heart disease"
    else:
        msg="U are  ok"
    m.showinfo(title="heart disease predciction",message=msg)
    
    
def reset():
    Esex.delete(0,END)
    Eage.delete(0,END)
    Ecig.delete(0,END)
    Ebpmd.delete(0,END)
    Estroke.delete(0,END)
    Ediabetes.delete(0,END)
    Etotchol.delete(0,END)
    Esysbp.delete(0,END)
    Ebmi.delete(0,END)
    Eheartrate.delete(0,END)
    Eglu.delete(0,END)
w=Tk()
w.title("Coronary Heart Disease Predictor")
#  1st  row
L=Label(text="CORONARY  HEART DISEASE  PREDICTION",font=('arial',30,'bold'),\
        relief='solid',bg='pink')
L.grid (row=1,column=1,columnspan=6)
# 2nd row 
Lsex=Label(w,text="Sex (0-F,1-M)",font=('arial',20,'bold'))
Esex=Entry(w,font=('arial',20,'bold'),width=5)
Lage=Label(w,text=" AGE ",font=('arial',20,'bold'))
Eage=Entry(w,font=('arial',20,'bold'),width=5)
Lcig=Label(w,text="Cig Per day",font=('arial',20,'bold'))
Ecig=Entry(w,font=('arial',20,'bold'),width=5)
Lsex.grid(row=2,column=1)
Esex.grid(row=2,column=2)
Lage.grid(row=2,column=3)
Eage.grid(row=2,column=4)
Lcig.grid(row=2,column=5)
Ecig.grid(row=2,column=6)
#####  3rd  row
Lbpmd=Label(w,text="BP Medicine(0-1",font=('arial',20,'bold'))
Ebpmd=Entry(w,font=('arial',20,'bold'),width=5)
Lstroke=Label(w,text="Prevalent Stroke(0-1) ",font=('arial',20,'bold'))
Estroke=Entry(w,font=('arial',20,'bold'),width=5)
Ldiabetes=Label(w,text="Diabetes(0-1)",font=('arial',20,'bold'))
Ediabetes=Entry(w,font=('arial',20,'bold'),width=5)
Lbpmd.grid(row=3,column=1)
Ebpmd.grid(row=3,column=2)
Lstroke.grid(row=3,column=3)
Estroke.grid(row=3,column=4)
Ldiabetes.grid(row=3,column=5)
Ediabetes.grid(row=3,column=6)
###  4th  row 
Ltotchol=Label(w,text="Total Cholesterol",font=('arial',20,'bold'))
Etotchol=Entry(w,font=('arial',20,'bold'),width=5)
Lsysbp=Label(w,text="Systolic BP ",font=('arial',20,'bold'))
Esysbp=Entry(w,font=('arial',20,'bold'),width=5)
Lbmi=Label(w,text="BMI",font=('arial',20,'bold'))
Ebmi=Entry(w,font=('arial',20,'bold'),width=5)
Ltotchol.grid(row=4,column=1)
Etotchol.grid(row=4,column=2)
Lsysbp.grid(row=4,column=3)
Esysbp.grid(row=4,column=4)
Lbmi.grid(row=4,column=5)
Ebmi.grid(row=4,column=6)
# 5th row 
Lheartrate=Label(w,text="Heart Rate",font=('arial',20,'bold'))
Eheartrate=Entry(w,font=('arial',20,'bold'),width=5)
Lglu=Label(w,text="Glucose ",font=('arial',20,'bold'))
Eglu=Entry(w,font=('arial',20,'bold'),width=5)
Lheartrate.grid(row=5,column=1)
Eheartrate.grid(row=5,column=2)
Lglu.grid(row=5,column=3)
Eglu.grid(row=5,column=4)
Bbest=Button(w,text="BEST MODEL",font=('arial',20,'bold'),bg='cyan',command=best)
Bbest.grid(row=5,column=5,columnspan=2)
# 6th row
Bsub=Button(w,text="SUBMIT",font=('arial',20,'bold'),bg='pink',command=submit)
Bres=Button(w,text="RESET",font=('arial',20,'bold'),bg='pink',command=reset)
Bsub.grid(row=6,column=1,columnspan=3)
Bres.grid(row=6,column=4,columnspan=3)
w.mainloop()