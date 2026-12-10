import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv('/storage/emulated/0/Download/career_recommendation.csv')

scaler = StandardScaler()

x = df[['Logical_Thinking', 'Creativity', 'Coding_Interest',
        'Biology_Interest', 'Communication', 'Problem_Solving',
        'Mathematical_Ability', 'Art_Interest']]

y = df['Career_Domain']

x_train, x_test, y_train, y_test = train_test_split(
    x, y, random_state=42, stratify=y, test_size=0.2
)

x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)

model = LogisticRegression()
model2 = KNeighborsClassifier(n_neighbors=3)
model3 = DecisionTreeClassifier()

model.fit(x_train_scaled, y_train)
model2.fit(x_train_scaled, y_train)
model3.fit(x_train_scaled, y_train)

while True:
    print('Welcome ! to Smart Career Recommendation System:---')

    l = int(input('enter score in logical thinking out of 10 :--'))
    c = int(input('enter score in creativity out of 10:-'))
    ci = int(input('enter score in coding interest out of 10 :--'))
    bi = int(input('enter score in biology out of 10:-'))
    co = int(input('enter score in communication out of 10:--'))
    ps = int(input('enter problem solving score out of 10:--'))
    ma = int(input('enter your mathematical ability score out of 10:--'))
    ai = int(input('enter your art score out of 10:--'))

    arr = np.array([[l, c, ci, bi, co, ps, ma, ai]])
    scaled = scaler.transform(arr)

    m1p = model.predict(scaled)
    m2p = model2.predict(scaled)
    m3p = model3.predict(scaled)

    print('prediction by LOGISTIC REGRESSION MODEL:---')

    if m1p == 0:
        print('probably you have to choose ROBOTICS.')
    elif m1p == 1:
        print('probably you have to choose SOFTWARE_DEVELOPMENT.')
    elif m1p == 2:
        print('probably you have to choose DESIGNING')
    elif m1p == 3:
        print('probably you have to choose HEALTHCARE.')
    else:
        print('probably you have to choose business.')

    print('prediction by KNN MODEL')

    if m2p == 0:
        print('probably you have to choose ROBOTICS.')
    elif m2p == 1:
        print('probably you have to choose SOFTWARE_DEVELOPMENT.')
    elif m2p == 2:
        print('probably you have to choose DESIGNING')
    elif m2p == 3:
        print('probably you have to choose HEALTHCARE.')
    else:
        print('probably you have to choose business.')

    print('prediction by DECISION TREE MODEL')

    if m3p == 0:
        print('probably you have to choose ROBOTICS.')
    elif m3p == 1:
        print('probably you have to choose SOFTWARE_DEVELOPMENT.')
    elif m3p == 2:
        print('probably you have to choose DESIGNING')
    elif m3p == 3:
        print('probably you have to choose HEALTHCARE.')
    else:
        print('probably you have to choose business.')

    p = model.predict_proba(scaled)
    print(p.ndim)

    p = np.argsort(p)[0][::-1]
    print(p)
    print(type(p))

    p1 = p[0]
    p2 = p[1]
    p3 = p[2]

    print(p1)

    m1 = model2.predict_proba(scaled)
    m1 = m1.argsort()[0][::-1]

    m2 = m1[0]
    m3 = m1[1]
    m4 = m1[2]

    l2 = model3.predict_proba(scaled)
    l2 = l2.argsort()[0][::-1]

    l1 = l2[0]
    l12 = l2[1]
    l3 = l2[2]

    print('TOP 3 PREDICTION BY LOGISTIC REGRESSION MODEL')

    if p1 == 0:
        print('1.Ai_Robotics')
    elif p1 == 1:
        print('1.Software_Development')
    elif p1 == 2:
        print('1.Design')
    elif p1 == 3:
        print('1.Healthcare')
    elif p1 == 4:
        print('1.Business')

    if p2 == 0:
        print("2.Ai_Robotics")
    elif p2 == 1:
        print('2.Software_Development')
    elif p2 == 2:
        print('2.Design')
    elif p2 == 3:
        print('2.Healthcare')
    elif p2 == 4:
        print('2.Business')

    if p3 == 0:
        print("3.Ai_Robotics")
    elif p3 == 1:
        print('3.Software_Development')
    elif p3 == 2:
        print('3.Design')
    elif p3 == 3:
        print('3.Healthcare')
    elif p3 == 4:
        print('3.Business')

    print('TOP 3 PREDICTION BY KNN MODEL:--')

    if m2 == 0:
        print("1.Ai_Robotics")
    elif m2 == 1:
        print('1.Software_Development')
    elif m2 == 2:
        print('1.Design')
    elif m2 == 3:
        print('1.Healthcare')
    elif m2 == 4:
        print('1.Business')

    if m3 == 0:
        print("2.Ai_Robotics")
    elif m3 == 1:
        print('2.Software_Development')
    elif m3 == 2:
        print('2.Design')
    elif m3 == 3:
        print('2.Healthcare')
    elif m3 == 4:
        print('2.Business')

    if m4 == 0:
        print("3.Ai_Robotics")
    elif m4 == 1:
        print('3.Software_Development')
    elif m4 == 2:
        print('3.Design')
    elif m4 == 3:
        print('3.Healthcare')
    elif m4 == 4:
        print('3.Business')

    print('TOP 3 PREDICTION BY DECISION TREE MODEL:--')

    if l1 == 0:
        print("1.Ai_Robotics")
    elif l1 == 1:
        print('1.Software_Development')
    elif l1 == 2:
        print('1.Design')
    elif l1 == 3:
        print('1.Healthcare')
    elif l1 == 4:
        print('1.Business')

    if l12 == 0:
        print('2.Ai_Robotics')
    elif l12 == 1:
        print('2.Software_Development')
    elif l12 == 2:
        print('2.Design')
    elif l12 == 3:
        print('2.Healthcare')
    elif l12 == 4:
        print('2.Business')

    if l3 == 0:
        print('3.Ai_Robotics')
    elif l3 == 1:
        print('3.Software_Development')
    elif l3 == 2:
        print('3.Design')
    elif l3 == 3:
        print('3.Healthcare')
    elif l3 == 4:
        print('3.Business')
