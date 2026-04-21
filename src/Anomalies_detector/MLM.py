import pickle

import pandas as pd
from sklearn.ensemble import IsolationForest

import matplotlib.pyplot as plt

def use_existing_model(data):
    file_name = input("Enter the name of pickle file:")
    with open(file_name, 'rb') as f:
        model = pickle.load(f)

    # FIELDS
    
    # IPv4
    # src
    column = 'src'
    outliers = model.fit_predict(data[[column]])
    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    outliers_values = data[outliers == -1][column].to_numpy()
    print("Number of outliers:", sum(outliers == -1))
    print("Percentage of outliers:", 100 * sum(outliers == -1) / len(data))
    print("outliers_values: ", outliers_values)
    print("outliers: \n", data[outliers == -1], type(data[outliers == -1]))
    
    # tos
    column = 'tos'
    outliers = model.fit_predict(data[[column]])
    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    outliers_values = data[outliers == -1][column].to_numpy()
    print("Number of outliers:", sum(outliers == -1))
    print("Percentage of outliers:", 100 * sum(outliers == -1) / len(data))
    print("outliers_values: ", outliers_values)
    print("outliers: \n", data[outliers == -1], type(data[outliers == -1]))
    
    # id
    column = 'id'
    outliers = model.fit_predict(data[[column]])
    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    outliers_values = data[outliers == -1][column].to_numpy()
    print("Number of outliers:", sum(outliers == -1))
    print("Percentage of outliers:", 100 * sum(outliers == -1) / len(data))
    print("outliers_values: ", outliers_values)
    print("outliers: \n", data[outliers == -1], type(data[outliers == -1]))
    
def detect_outliers(model, field_name):
    column = field_name
    
    data = pd.read_csv('./generated/formatted_capture.csv')

    # Predict outliers using the loaded model
    outliers = model.fit_predict(data[[column]])

    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    
    outliers_values = data[outliers == -1][field_name].to_numpy()
    
    return outliers_values, data[outliers == -1]

def learn(data):
    fig, axs = plt.subplots(2, 2, figsize=(10, 5))

    # FIELDS
    
    # IPv4
    # src
    print('\n[SRC]')
    column = 'src'
    model = IsolationForest(contamination=0.001)
    outliers = model.fit_predict(data[[column]])
    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    outliers_values = data[outliers == -1][column].to_numpy()
    print("Number of outliers:", sum(outliers == -1))
    print("Percentage of outliers:", 100 * sum(outliers == -1) / len(data))
    print("outliers_values: ", outliers_values)
    print("outliers: \n", data[outliers == -1], type(data[outliers == -1]))
    axs[0][0].hist(data[column], bins='auto', edgecolor='black', histtype=u'step')
    for anomaly in outliers_values:
        axs[0][0].axvline(x=anomaly, color='r', linestyle='--')
    axs[0][0].set_title(column)
    axs[0][0].set_xlabel('Value')
    axs[0][0].set_ylabel('Frequency')
    
    # tos
    print('\n[TOS]')
    column = 'tos'
    model = IsolationForest(contamination=0.001)
    outliers = model.fit_predict(data[[column]])
    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    outliers_values = data[outliers == -1][column].to_numpy()
    print("Number of outliers:", sum(outliers == -1))
    print("Percentage of outliers:", 100 * sum(outliers == -1) / len(data))
    print("outliers_values: ", outliers_values)
    print("outliers: \n", data[outliers == -1], type(data[outliers == -1]))
    axs[0][1].hist(data[column], bins='auto', edgecolor='black', histtype=u'step')
    for anomaly in outliers_values:
        axs[0][1].axvline(x=anomaly, color='r', linestyle='--')
    axs[0][1].set_title(column)
    axs[0][1].set_xlabel('Value')
    axs[0][1].set_ylabel('Frequency')
    
    # id
    print('\n[ID]')
    column = 'id'
    model = IsolationForest(contamination=0.001)
    outliers = model.fit_predict(data[[column]])
    # Add a new column to the DataFrame indicating whether each row is an outlier or not
    data['Outlier'] = outliers == -1
    outliers_values = data[outliers == -1][column].to_numpy()
    print("Number of outliers:", sum(outliers == -1))
    print("Percentage of outliers:", 100 * sum(outliers == -1) / len(data))
    print("outliers_values: ", outliers_values)
    print("outliers: \n", data[outliers == -1], type(data[outliers == -1]))
    axs[1][0].hist(data[column], bins='auto', edgecolor='black', histtype=u'step')
    for anomaly in outliers_values:
        axs[1][0].axvline(x=anomaly, color='r', linestyle='--')
    axs[1][0].set_title(column)
    axs[1][0].set_xlabel('Value')
    axs[1][0].set_ylabel('Frequency')
    
    plt.tight_layout()
    plt.show()    
    
    save_model_bool = input("Do you want to save the model? (Y/n)" )
    if save_model_bool.upper() == "Y" or save_model_bool == "":
        with open("model.pkl", 'wb') as f:
            pickle.dump(model, f)