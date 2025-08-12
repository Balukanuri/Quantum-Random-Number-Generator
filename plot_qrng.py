import plotly.express as px
import pandas as pd
from quantum_rng import qrng_number

# Generate 500 random numbers
data = []
for _ in range(500):
    num = qrng_number()
    decimal_val = int(num, 2)
    data.append({"Binary": num, "Decimal": decimal_val})

# Convert to DataFrame
df = pd.DataFrame(data)

# Create histogram for randomness distribution
fig = px.histogram(df, x="Decimal", nbins=20, title="Quantum RNG Distribution", 
                   labels={"Decimal": "Random Number (Decimal)"},
                   color_discrete_sequence=["#636EFA"])
fig.update_layout(bargap=0.1)
fig.show()
