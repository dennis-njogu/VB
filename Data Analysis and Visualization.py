# ==============================
# 1. SETUP & LOAD DATA
# ==============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("system_logins.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())


# ==============================
# 2. DATA CLEANING
# ==============================

print("\nMissing Values:")
print(df.isnull().sum())

# Drop missing values
df = df.dropna()

# Convert timestamp to datetime
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Create hour column
df['hour'] = df['timestamp'].dt.hour

print("\nCleaned Data Preview:")
print(df.head())


# ==============================
# 3. EXPLORATORY ANALYSIS
# ==============================

# Failed vs Successful logins
login_counts = df['success'].value_counts()

plt.figure()
login_counts.plot(kind='bar')
plt.title("Successful vs Failed Logins")
plt.xlabel("Login Status (True=Success, False=Failed)")
plt.ylabel("Count")
plt.show()

print("\nLogin Counts:")
print(login_counts)


# Top 5 users with most failed logins
failed_logins = df[df['success'] == False]

top_users = failed_logins['user_id'].value_counts().head(5)

print("\nTop 5 Users with Most Failed Logins:")
print(top_users)


# Unique IP addresses per country
ip_country = df.groupby('country')['ip_address'].nunique()

print("\nUnique IP Addresses per Country:")
print(ip_country)


# ==============================
# 4. TIME-BASED PATTERNS
# ==============================

# Login attempts per hour
hourly_logins = df.groupby('hour').size()

plt.figure()
hourly_logins.plot(kind='line', marker='o')
plt.title("Login Attempts per Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Logins")
plt.show()


# Hour with highest failed logins
failed_hour = failed_logins.groupby('hour').size()
peak_hour = failed_hour.idxmax()

print("\nHour with Highest Failed Logins:", peak_hour)

print("\nComment:")
print("If many failed logins occur during late-night hours, it may indicate suspicious activity such as brute-force attacks.")


# ==============================
# 5. SIMPLE FORENSICS CHECK
# ==============================

# Sort data
df_sorted = df.sort_values(by=['user_id', 'timestamp'])

# Shift columns
df_sorted['prev_success'] = df_sorted.groupby('user_id')['success'].shift(1)
df_sorted['prev_time'] = df_sorted.groupby('user_id')['timestamp'].shift(1)

# Time difference in minutes
df_sorted['time_diff'] = (df_sorted['timestamp'] - df_sorted['prev_time']).dt.total_seconds() / 60

# Suspicious: failed followed by success within 5 minutes
suspicious = df_sorted[
    (df_sorted['success'] == True) &
    (df_sorted['prev_success'] == False) &
    (df_sorted['time_diff'] <= 5)
]

# Count failed logins per user
failed_counts = failed_logins['user_id'].value_counts()

# Users with >10 failed attempts
high_fail_users = failed_counts[failed_counts > 10].index

# Final flagged users
flagged_users = suspicious[suspicious['user_id'].isin(high_fail_users)]['user_id'].unique()

print("\nSuspicious User IDs:")
print(flagged_users)


# ==============================
# 6. REPORT
# ==============================

print("\n===== SUMMARY REPORT =====")

print("""
The analysis revealed a significant number of failed login attempts compared to successful ones.
A few users accounted for a high number of failed login attempts, suggesting possible brute-force attacks.
Login activity showed peaks at certain hours, with some occurring during unusual times.
Some users were flagged for having more than 10 failed login attempts followed by a successful login within 5 minutes.
This pattern strongly indicates possible unauthorized access or compromised accounts.

RECOMMENDATIONS:
1. Implement account lockout after multiple failed login attempts.
2. Enable multi-factor authentication (MFA) to improve security.
""")