# TAC 116
# FINAL PROJECT OPTION 2
# Pyotr Sysak
# sysak@usc.edu

import csv
import pandas as pd
import numpy as np

def load_activities(csv_filename):
# this function reads the CSV file and returns list of activities as dictionaries
    df = pd.read_csv(csv_filename)

    df["Activity Date Parsed"] = pd.to_datetime(df["Activity Date"]) # properly storing dates and times
    df = df.sort_values("Activity Date Parsed", ascending=False) # descending order
    df["Distance"] = pd.to_numeric(df["Distance"], errors="coerce") # don't want garbage in our data sets so any errors are just labeled as N/A
    df["Elapsed Time"] = pd.to_numeric(df["Elapsed Time"], errors="coerce") # same here

    df["Pace"] = (df["Elapsed Time"] / 60) / df["Distance"] # calculating pace

    df["Week"] = df["Activity Date Parsed"].dt.to_period("W") # parsing and quantifying weeks and their corresponding data

    return df

def activity_types(df):
# this function takes the given list of activities and returns the different types like runs, swims, or bike rides
    types = df["Activity Type"].dropna().unique() # looking for unique types
    return list(types)

def filter_activities(df, activity_type):
# this function filters the activities based on their type
    return df[df["Activity Type"] == activity_type]

def total_distance(df):
# this function computes the total distance
    return df["Distance"].sum(skipna=True) # skip over garbage that we labeled as N/A earlier

def last_activity(df):
# this function, takes in the data frame, checks if its empty, if not it returns the values that correspond to the most recent activity (at the top since we are in descending order)
    if df.empty:
        return pd.Series(dtype=object) # this is how we are setting data frames as empty so we can check in main.py
    else:
        return df.iloc[0]

def first_activity(df, activity_type):
# similar to last_activity, accept this also takes into account the activity type this also takes the last element since we are in descending order
    df_type = filter_activities(df, activity_type)
    if df_type.empty:
        return pd.Series(dtype=object)
    return df_type.iloc[-1]

def type_count(df):

    return df["Activity Type"].value_counts()

def longest_activity(df_type):
# this function accepts the df of certain activity, checks if its empty, and then finds the index of the greatest distance
    if df_type.empty:
        return pd.Series(dtype=object)
    index = df_type["Distance"].idxmax()
    return df_type.loc[index]

def fastest_activity(df_type):
# this function works similar to longest_distance except it gets the index with the quickest pace
    if df_type.empty:
        return pd.Series(dtype=object)
    index = df_type["Pace"].idxmin()
    return df_type.loc[index]