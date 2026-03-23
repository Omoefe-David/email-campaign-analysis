import pandas as pd
import matplotlib.pyplot as plt
import os

# LOAD DATA
df = pd.read_csv('email_campaigns.csv')

# CALCULATE KEY METRICS
df['open_rate'] = (df['emails_opened'] / df['emails_sent'] * 100).round(2)
df['ctr'] = (df['links_clicked'] / df['emails_sent'] * 100).round(2)
df['unsubscribe_rate'] = (df['unsubscribes'] / df['emails_sent'] * 100).round(2)
df['bounce_rate'] = (df['bounces'] / df['emails_sent'] * 100).round(2)

print("=== OVERALL CAMPAIGN METRICS ===")
print(f"Total Campaigns: {len(df)}")
print(f"Total Emails Sent: {df['emails_sent'].sum():,}")
print(f"Average Open Rate: {df['open_rate'].mean():.2f}%")
print(f"Average CTR: {df['ctr'].mean():.2f}%")
print(f"Average Unsubscribe Rate: {df['unsubscribe_rate'].mean():.2f}%")
print()

print("=== TOP 5 CAMPAIGNS BY OPEN RATE ===")
top_open = df[['campaign_name','open_rate','ctr']].sort_values('open_rate', ascending=False).head(5)
print(top_open.to_string(index=False))
print()

print("=== PERFORMANCE BY CAMPAIGN TYPE ===")
type_perf = df.groupby('campaign_name').agg(
    avg_open_rate=('open_rate','mean'),
    avg_ctr=('ctr','mean'),
    total_sent=('emails_sent','sum')
).round(2).sort_values('avg_open_rate', ascending=False)
print(type_perf.to_string())
print()

print("=== PERFORMANCE BY AUDIENCE SEGMENT ===")
seg_perf = df.groupby('segment').agg(
    avg_open_rate=('open_rate','mean'),
    avg_ctr=('ctr','mean'),
    total_campaigns=('campaign_id','count')
).round(2).sort_values('avg_open_rate', ascending=False)
print(seg_perf.to_string())
print()

df['send_date'] = pd.to_datetime(df['send_date'])
df['month'] = df['send_date'].dt.to_period('M')
monthly = df.groupby('month').agg(
    avg_open_rate=('open_rate','mean'),
    avg_ctr=('ctr','mean'),
    total_sent=('emails_sent','sum')
).round(2)
print("=== MONTHLY PERFORMANCE TREND ===")
print(monthly.to_string())
print()

os.makedirs('charts', exist_ok=True)

plt.figure(figsize=(10, 5))
type_open = df.groupby('campaign_name')['open_rate'].mean().sort_values(ascending=False)
type_open.plot(kind='bar', color=['#C85A1E','#2D6A4F','#3A5FCD','#8A8278','#C2CDFF','#E8B99A'])
plt.title('Average Open Rate by Campaign Type', fontsize=14, fontweight='bold')
plt.xlabel('Campaign Type')
plt.ylabel('Open Rate (%)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('charts/open_rate_by_type.png')
plt.close()
print("Chart 1 saved.")

plt.figure(figsize=(8, 5))
seg_ctr = df.groupby('segment')['ctr'].mean().sort_values(ascending=False)
seg_ctr.plot(kind='bar', color=['#C85A1E','#2D6A4F','#3A5FCD','#8A8278'])
plt.title('Average CTR by Audience Segment', fontsize=14, fontweight='bold')
plt.xlabel('Segment')
plt.ylabel('CTR (%)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('charts/ctr_by_segment.png')
plt.close()
print("Chart 2 saved.")

plt.figure(figsize=(10, 5))
monthly['avg_open_rate'].plot(kind='line', marker='o', color='#C85A1E', linewidth=2.5, markersize=7)
plt.title('Monthly Open Rate Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Average Open Rate (%)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('charts/monthly_open_rate.png')
plt.close()
print("Chart 3 saved.")

plt.figure(figsize=(9, 6))
plt.scatter(df['open_rate'], df['ctr'], color='#C85A1E', alpha=0.7, s=100, edgecolors='#3D3830', linewidth=0.5)
for i, row in df.iterrows():
    plt.annotate(f"C{row['campaign_id'][1:]}", (row['open_rate'], row['ctr']),
                textcoords="offset points", xytext=(5,5), fontsize=7, color='#8A8278')
plt.title('Open Rate vs CTR per Campaign', fontsize=14, fontweight='bold')
plt.xlabel('Open Rate (%)')
plt.ylabel('CTR (%)')
plt.tight_layout()
plt.savefig('charts/open_rate_vs_ctr.png')
plt.close()
print("Chart 4 saved.")

print()
print("All done! Check your charts folder.")
