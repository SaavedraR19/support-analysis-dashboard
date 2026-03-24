import pandas as pd

ruta = r"C:\Users\USER\Desktop\Lucas\archive\customer_support_tickets_200k.csv"

df = pd.read_csv(ruta)

# -------------------------
# CONVERTIR FECHAS
# -------------------------
df["ticket_created_date"] = pd.to_datetime(df["ticket_created_date"])
df["ticket_resolved_date"] = pd.to_datetime(df["ticket_resolved_date"])

# -------------------------
# CREAR COLUMNAS NUEVAS
# -------------------------
df["hour"] = df["ticket_created_date"].dt.hour
df["day"] = df["ticket_created_date"].dt.date
df["weekday"] = df["ticket_created_date"].dt.day_name()

# -------------------------
# ANÁLISIS
# -------------------------

# Horas pico
print("Tickets por hora:")
print(df["hour"].value_counts().sort_index())

# Tiempo promedio
print("\nTiempo de respuesta promedio:")
print(df["first_response_time_hours"].mean())

print("\nTiempo de resolución promedio:")
print(df["resolution_time_hours"].mean())

# SLA
print("\nSLA breached:")
print(df["sla_breached"].value_counts())

Tickets creados por día
tickets_por_dia = df.groupby("day").size()

print("\nTickets por día:")
print(tickets_por_dia.head())

 Tickets resueltos por día
resueltos_por_dia = df.groupby(df["ticket_resolved_date"].dt.date).size()

print("\nTickets resueltos por día:")
print(resueltos_por_dia.head())


# BACKLOG

creados = df.groupby("day").size()
resueltos = df.groupby(df["ticket_resolved_date"].dt.date).size()

# Unir
backlog_df = pd.DataFrame({
    "creados": creados,
    "resueltos": resueltos
}).fillna(0)

# Calcular acumulado
backlog_df["backlog"] = (backlog_df["creados"] - backlog_df["resueltos"]).cumsum()

print("\nBacklog:")
print(backlog_df.head(10))


print("\nTiempo de resolución por prioridad:")
print(df.groupby("priority")["resolution_time_hours"].mean())

print("\nTiempo de resolución por canal:")
print(df.groupby("channel")["resolution_time_hours"].mean())

print("\nTiempo de resolución por complejidad:")
print(df.groupby("issue_complexity_score")["resolution_time_hours"].mean())

print("\nCantidad de tickets por segmento:")
print(df["customer_segment"].value_counts())

print("\nCorrelación tiempo vs satisfacción:")
print(df[["resolution_time_hours", "customer_satisfaction_score"]].corr())

print("\nTickets escalados:")
print(df["escalated"].value_counts())

print("\nTiempo de resolución por categoría:")
print(df.groupby("category")["resolution_time_hours"].mean())