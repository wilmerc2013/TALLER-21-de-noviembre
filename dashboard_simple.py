
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('sales_data_2024.csv')

fig = plt.figure(figsize=(15, 8))
fig.suptitle('DASHBOARD OFICIAL DE VENTAS 2024', fontsize=17, fontweight='bold', color='#1F618D')

ax1 = plt.subplot(2, 2, 1)
ventas_por_producto = df.groupby('Product')['Sales'].sum()
ax1.bar(range(len(ventas_por_producto)), ventas_por_producto.values, color='#6A1B9A')
ax1.set_xticks(range(len(ventas_por_producto)))
ax1.set_xticklabels(ventas_por_producto.index, rotation=45)
ax1.set_title('Ventas Totales por Producto')
ax1.set_ylabel('Ventas ($)')

ax2 = plt.subplot(2, 2, 2)
ventas_por_region = df.groupby('Region')['Sales'].sum()
colores = ['#1F618D', '#E74C3C', '#2ECC71', '#F1C40F', '#884EA0']
ax2.pie(ventas_por_region.values, labels=ventas_por_region.index, autopct='%1.1f%%', colors=colores)
ax2.set_title('Participación Regional en Ventas')

ax3 = plt.subplot(2, 2, 3)
df['Date'] = pd.to_datetime(df['Date'])
ventas_diarias = df.groupby('Date')['Sales'].sum()
ax3.plot(ventas_diarias.index, ventas_diarias.values, color='#D35400', linewidth=2, marker='o')
ax3.set_title('Tendencia de Ventas por Día')
ax3.set_xlabel('Fecha')
ax3.set_ylabel('Ventas ($)')
ax3.grid(True, alpha=0.3)
ax3.tick_params(axis='x', rotation=45)

ax4 = plt.subplot(2, 2, 4)
top_5 = ventas_por_producto.nlargest(5)
ax4.barh(range(len(top_5)), top_5.values, color='#A93226')
ax4.set_yticks(range(len(top_5)))
ax4.set_yticklabels(top_5.index)
ax4.set_title('Top 5 Productos Más Vendidos')
ax4.set_xlabel('Ventas ($)')

plt.tight_layout()
plt.savefig('mi_dashboard_ventas.png', dpi=150, bbox_inches='tight')
plt.show()
