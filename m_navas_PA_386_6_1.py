import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

expense_category = ['Groceries', 'Utilities', 'Transportation', 'Dining out', 'Entertainment']
amount_spent = [500, 300, 200, 400, 250]
colors = ['blue', 'orange', 'green', 'red', 'purple']

plt.barh(expense_category, amount_spent, color=colors, height=0.8)
plt.xlabel('Amount Spent')
plt.ylabel('Expense Categories')
plt.title('Monthly Expenses Distribution', fontsize=20)
plt.show()