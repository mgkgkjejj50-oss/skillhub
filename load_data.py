
import pandas as pd

# Load opportunities from CSV
opportunities = pd.read_csv("opportunities.csv")

# Display all opportunities
print(opportunities)

# Display total number
print("\nTotal opportunities:", len(opportunities))

# Display only opportunity titles
print("\nOpportunity Titles:")
print(opportunities["title"])

 