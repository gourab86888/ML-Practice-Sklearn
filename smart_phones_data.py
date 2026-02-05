import pandas as pd
import numpy as np  

#set random seed for reproducibility
np.random.seed(42)

#Define the number of rows
num_rows = 1000

#Generate Data
data = {
    'camera': np.random.randint(8, 201, size=num_rows), #in megapixels (8 to 200)
    'age': np.random.randint(1, 4, size=num_rows), #Age in years (1 to 3)
    'ram': np.random.choice([4,6,8,12,16], size=num_rows), #RAM in GB (4,6,8,12,16)
    'cpu_score': np.random.randint(40, 101, size=num_rows), #CPU score (40 to 100)
    'slot_sd':np.random.randint(0, 2, size=num_rows), #SD card slot (0 = No, 1 = Yes)
    'sims': np.random.choice([1,2], size=num_rows), #Number of SIMs (1 or 2)
    'price': np.random.randint(8000, 700001, size=num_rows) #Price in INR (8000 to 700000)
}

#Create DataFrame
smartphones_df = pd.DataFrame(data) 

#Save to CSV
smartphones_df.to_csv('smartphones_data.csv', index=False)

#Display first few rows of the DataFrame
print(smartphones_df.head())   