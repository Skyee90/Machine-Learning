import matplotlib.pyplot as plt
import seaborn as sns



# NOW if we want customize the  axis  we need to do this:- 
years = [2020, 2021, 2022, 2023]
ripe_apples = [0.55, 0.69, 0.87, 0.92]

plt.plot(years, ripe_apples)
plt.xlabel("Year")
plt.ylabel("Ripe Apples (per hectare)")
plt.title("Ripe Apple Production Over Years")
plt.show()

# Second plot - Multiple Fruits
plt.figure(2)
# Create matching year range for the data points
year = list(range(2000, 2009))  # 9 years to match data length
banana = [0.34, 0.66, 0.87, 0.77, 0.32, 0.12, 0.65, 0.79, 0.99]
grape = [0.45, 0.56, 0.55, 0.57, 0.12, 0.89, 0.92, 0.95, 0.42]

plt.plot(year, banana, label='Banana', marker='o', color='y', linestyle='-')  # yellow line with circles
plt.plot(year, grape, label='Grape', marker='x', color='g', linestyle='--')  # green dashed line with x markers
plt.xlabel("Year")
plt.ylabel("Fruits (per ton)")
plt.title("Fruit Production Comparison")
plt.legend()
plt.grid(True)
plt.show()










