import random
import pandas as pd
from datetime import datetime, timedelta

# ---------- CONFIG ----------
NUM_CUSTOMERS = 1000
WEEKS_OF_DATA = 12

COMPANIES = [
    "Atomix", "BlueTech", "CloudNova", "DevWorks", "Finora", "GrowAI",
    "HyperStack", "Innova", "JupiterCorp", "Kubix", "LogicLoop",
    "MetaSys", "NeuraSoft", "Optima", "PixelOne", "QuickBase",
    "Radeonix", "ScaleUp", "Techify", "Unary.io"
]

PLANS = ["Free", "Pro", "Enterprise"]
ONBOARDING_STATUS = ["completed", "in_progress", "not_started"]

# ---------- FUNCTIONS ----------

def random_date(start_days_ago=180):
    start = datetime.now() - timedelta(days=start_days_ago)
    end = datetime.now()
    return start + (end - start) * random.random()

def calculate_health(logins, features, tickets):
    score = (logins * 3) + (features * 10) - (tickets * 15)
    return max(0, min(100, score + random.randint(-10, 10)))

def generate_customers():
    customers = []

    for i in range(1, NUM_CUSTOMERS + 1):
        cust_id = f"C{i:04d}"
        company = random.choice(COMPANIES) + f" {i}"
        plan = random.choices(PLANS, weights=[0.4, 0.4, 0.2])[0]
        onboard = random.choices(ONBOARDING_STATUS, weights=[0.6, 0.3, 0.1])[0]

        start_date = random_date(365)
        last_active = start_date + timedelta(days=random.randint(3, 300))

        nps = random.randint(1, 10)
        support_tickets = random.randint(0, 5)

        logins = random.randint(1, 30)
        features = random.randint(1, 8)

        health = calculate_health(logins, features, support_tickets)

        churn_risk = "High" if health < 30 else "Medium" if health < 65 else "Low"

        upsell_ready = "Yes" if plan != "Enterprise" and health > 75 and nps >= 8 else "No"

        customers.append([
            cust_id, company, plan, onboard,
            start_date.date(), last_active.date(),
            logins, features, support_tickets,
            health, nps, churn_risk, upsell_ready
        ])

    df = pd.DataFrame(customers, columns=[
        "customer_id", "company_name", "plan", "onboarding_status",
        "start_date", "last_active_date", "weekly_logins",
        "features_used", "support_tickets",
        "health_score", "nps_score", "churn_risk", "upsell_ready"
    ])

    df.to_csv("sample_data/customers.csv", index=False)
    print("✅ customers.csv generated with", len(df), "rows!")


def generate_usage():
    records = []

    for i in range(1, NUM_CUSTOMERS + 1):
        cust_id = f"C{i:04d}"

        for week in range(1, WEEKS_OF_DATA + 1):
            logins = random.randint(0, 35)
            features = random.randint(1, 8)
            active_users = random.randint(1, 15)
            support = random.randint(0, 5)

            records.append([
                cust_id, week, logins,
                features, active_users, support
            ])

    df = pd.DataFrame(records, columns=[
        "customer_id", "week",
        "logins", "features_used",
        "active_users", "support_tickets"
    ])

    df.to_csv("sample_data/usage_data.csv", index=False)
    print("✅ usage_data.csv generated with", len(df), "rows!")


# ---------- RUN ----------
if __name__ == "__main__":
    import os
    os.makedirs("sample_data", exist_ok=True)

    generate_customers()
    generate_usage()

    print("\n🔥 DATA GENERATION COMPLETE")
    print("Files created in /sample_data/")
