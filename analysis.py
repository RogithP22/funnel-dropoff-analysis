import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("output", exist_ok=True)

df = pd.read_csv("data/funnel_events_sample.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

df = df.drop_duplicates(subset=["user_id", "step"])

steps = [
    "visited_site",
    "signup_started",
    "details_filled",
    "email_verified",
    "purchase_completed"
]

stage_names = {
    "visited_site": "Visited Site",
    "signup_started": "Signup Started",
    "details_filled": "Details Filled",
    "email_verified": "Email Verified",
    "purchase_completed": "Purchase Completed"
}

users = (
    df.groupby("step")["user_id"]
    .nunique()
    .reindex(steps)
)

result = pd.DataFrame({
    "Stage": [stage_names[s] for s in steps],
    "Users": users.values
})

result["Conversion Rate (%)"] = (
    result["Users"] /
    result["Users"].shift(1) * 100
)

result.loc[0, "Conversion Rate (%)"] = 100

result["Drop-off Rate (%)"] = 100 - result["Conversion Rate (%)"]

result["Conversion Rate (%)"] = result["Conversion Rate (%)"].round(2)
result["Drop-off Rate (%)"] = result["Drop-off Rate (%)"].round(2)

overall_conversion = (
    result.iloc[-1]["Users"] /
    result.iloc[0]["Users"] * 100
)

largest_drop = result.iloc[1:]["Drop-off Rate (%)"].idxmax()

print("\n" + "="*60)
print("        WEBSITE / APP USER FUNNEL ANALYSIS")
print("="*60)

print("\nFunnel Summary\n")
print(result.to_string(index=False))

print("\nOverall Funnel Conversion : {:.2f}%".format(overall_conversion))

print(
    "\nLargest Drop-off : {} → {} ({:.2f}%)".format(
        result.loc[largest_drop-1, "Stage"],
        result.loc[largest_drop, "Stage"],
        result.loc[largest_drop, "Drop-off Rate (%)"]
    )
)

result.to_csv("output/funnel_analysis_results.csv", index=False)

plt.figure(figsize=(9,5))

bars = plt.bar(result["Stage"], result["Users"])

for bar in bars:
    h = bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        h+2,
        int(h),
        ha="center"
    )

plt.title("Website/App User Funnel")
plt.xlabel("Stage")
plt.ylabel("Unique Users")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("output/funnel_chart.png")

time_rows = []

for i in range(len(steps)-1):

    first = steps[i]
    second = steps[i+1]

    first_df = (
        df[df["step"] == first]
        [["user_id", "timestamp"]]
        .rename(columns={"timestamp":"start"})
    )

    second_df = (
        df[df["step"] == second]
        [["user_id", "timestamp"]]
        .rename(columns={"timestamp":"end"})
    )

    merged = first_df.merge(second_df, on="user_id")

    if len(merged) > 0:

        avg_minutes = (
            (merged["end"] - merged["start"])
            .dt.total_seconds()
            .mean()/60
        )

    else:
        avg_minutes = 0

    time_rows.append({
        "Transition":
        stage_names[first] + " → " + stage_names[second],
        "Average Time (Minutes)":
        round(avg_minutes,2)
    })

time_df = pd.DataFrame(time_rows)

time_df.to_csv(
    "output/time_to_convert.csv",
    index=False
)

print("\nAverage Time Between Stages\n")
print(time_df.to_string(index=False))

df["Segment"] = df["user_id"].str[-1].astype(int).apply(
    lambda x: "Segment A (0-4)" if x <=4 else "Segment B (5-9)"
)

segment = (
    df.groupby(["Segment","step"])["user_id"]
    .nunique()
    .unstack(fill_value=0)
)

segment = segment.reindex(columns=steps)

segment.columns = [stage_names[s] for s in steps]

segment.to_csv(
    "output/segment_analysis.csv"
)

print("\nSegment Comparison\n")
print(segment)

print("\nBusiness Recommendation\n")

print(
    "The largest user drop-off occurs between Details Filled and "
    "Email Verified. This suggests that the email verification "
    "process may be creating friction for users."
)

print(
    "\nSuggested Improvements"
)

print("- Send verification email immediately")
print("- Add a resend verification option")
print("- Reduce unnecessary form fields")
print("- Allow users to continue before verification")

plt.show()